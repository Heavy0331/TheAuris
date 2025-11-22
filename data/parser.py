# Copyright 2025 Daniel Underwood
# file: parser.py

# This module is related to taking the data obtained from scraping the Dead by Daylight wiki
# and converting it into an easy-to-read format, diffing it with current entries in the db.
from dataclasses import dataclass, fields
from typing import Any, Dict, List
import re

@dataclass
class Survivor:
    id: int
    name: str
    extra: Dict[str, Any]

    @property
    def gender(self):
        if "man" in self.extra['gender'].lower():
            return "male"
        if "woman" in self.extra['gender'].lower():
            return "female"
        else:
            return "other"

    def __getattr__(self, item):
        if item in self.extra:
            return self.extra[item]
        raise AttributeError(f"Unknown attribute {item}")

    def __setattr__(self, key, value):
        if key in self.__dataclass_fields__:
            super().__setattr__(key, value)
        else:
            self.extra[key] = value

@dataclass
class Killer:
    id: int
    name: str
    gender: str
    real_name: str
    power: str
    weapon: str
    diff: str
    speed: str
    radius: str

    extra: Dict[str, Any]

    def __getattr__(self, item):
        if item in self.extra:
            return self.extra[item]
        raise AttributeError(f"Unknown attribute {item}")

    def __setattr__(self, key, value):
        if key in self.__dataclass_fields__:
            super().__setattr__(key, value)
        else:
            self.extra[key] = value


item_rarities = {
    1: "Common",
    2: "Uncommon",
    3: "Rare",
    4: "Very Rare",
    5: "Visceral",
    8: "Event"
}

item_categories = {
    1: ""
}

######### BEGIN AI GENERATED CODE #########
# TODO: Rewrite this code on my own
def capture_table(file_path: str, capture_param: str) -> List[str]:
    table = []
    capture = False
    capture_str = capture_param + " = {"

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if stripped == capture_str:
                capture = True
                continue

            if capture:
                if stripped == "}":
                    break
                if stripped.startswith("--"):
                    continue

                table.append(stripped)
    return table

# Example line: ["All Hallows' Eve Lunchbox"]      = {id =  25, rarity = 8, category = 6, patch = "6.7.0", tags = {"halloweenEvent", "HealingProficiency", "SelfHeal"}},

def _strip_inline_comment(s: str) -> str:
    """Remove anything after -- unless it's inside a quoted string."""
    out, i, n, in_str, esc = [], 0, len(s), False, False
    while i < n:
        ch = s[i]
        if in_str:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            i += 1
            continue
        # not in string
        if ch == '"':
            in_str = True
            out.append(ch)
            i += 1
            continue
        if ch == "-" and i+1 < n and s[i+1] == "-":
            break  # start of comment
        out.append(ch)
        i += 1
    return "".join(out).rstrip()

def _split_top_level_commas(s: str) -> list[str]:
    """Split by commas not inside quotes or braces."""
    parts, buf = [], []
    brace_depth = 0
    in_str = False
    esc = False
    for ch in s:
        if in_str:
            buf.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        # not in string
        if ch == '"':
            in_str = True
            buf.append(ch)
            continue
        if ch == "{":
            brace_depth += 1
            buf.append(ch)
            continue
        if ch == "}":
            brace_depth = max(0, brace_depth - 1)
            buf.append(ch)
            continue
        if ch == "," and brace_depth == 0:
            part = "".join(buf).strip()
            if part:
                parts.append(part)
            buf = []
            continue
        buf.append(ch)
    # flush
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts

_num_re = re.compile(r"^-?\d+(?:\.\d+)?$")
_bool_re = re.compile(r"^(true|false)$", re.I)

def _parse_brace_list(s: str):
    """Parse a simple Lua list: { "A", "B" } or {1, 2}. Returns list[str|float|int]."""
    assert s.startswith("{") and s.endswith("}")
    inner = s[1:-1].strip()
    if not inner:
        return []
    items = _split_top_level_commas(inner)
    out = []
    for it in items:
        it = it.strip()
        if it.startswith('"') and it.endswith('"'):
            out.append(bytes(it[1:-1], "utf-8").decode("unicode_escape"))
        elif _num_re.match(it):
            out.append(int(it) if it.isdigit() or (it.startswith("-") and it[1:].isdigit()) else float(it))
        else:
            # fall back to raw token (e.g., true/false or identifiers)
            m = _bool_re.match(it)
            out.append(m.group(1).lower() == "true" if m else it)
    return out

def _parse_value(token: str):
    token = token.strip()
    if token.startswith('"') and token.endswith('"'):
        return bytes(token[1:-1], "utf-8").decode("unicode_escape")
    if token.startswith("{") and token.endswith("}"):
        return _parse_brace_list(token)
    if _bool_re.match(token):
        return token.lower() == "true"
    if _num_re.match(token):
        return int(token) if token.isdigit() or (token.startswith("-") and token[1:].isdigit()) else float(token)
    # fallback: bare word
    return token

_key_payload_re = re.compile(r'\["([^"]+)"\]\s*=\s*\{(.*)\}\s*,?\s*$')

def loadout_to_dict(line: str) -> dict:
    """
    Converts a string of datatable information into a dictionary.
    Example input:
      ["Decrepit Clapboard"] = {rarity = 2, patch = "6.1.0", tags = {"Haddonfield","RealmSelection"}, retired = true},
    """
    line = _strip_inline_comment(line).strip()
    m = _key_payload_re.search(line)
    if not m:
        return {}
    name, payload = m.group(1), m.group(2).strip()
    result = {"name": name}
    if not payload:
        return result

    for pair in _split_top_level_commas(payload):
        if not pair:
            continue
        # allow both `=` and `= ` spacing
        if "=" not in pair:
            continue
        key, val = pair.split("=", 1)
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        result[key] = _parse_value(val)
    return result
######### END AI-GENERATED CODE #########


if __name__ == "__main__":
    raw_survivors = capture_table("./out/module:datatable.txt", "survivors")
    killers = capture_table("./out/module:datatable.txt", "killers")
    items = capture_table("./out/module:datatable-loadout.txt", "p.items")
    offerings = capture_table('./out/module:datatable-loadout.txt', 'p.offerings')

    for survivor in raw_survivors:
        new_survivors = Survivor(**loadout_to_dict(survivor))
        for s in new_survivors:
            print(s)


