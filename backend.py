# Copyright 2025 Daniel Underwood

import json
import sqlite3
from dataclasses import dataclass, field

@dataclass
class CharacterInfo:
    name: str = ''
    alignment: str = ''
    perks: list = field(default_factory=list)
    icon: str = ''

    def to_dict(self):
        return {
            "name": self.name,
            "alignment": self.alignment,
            "perks": self.perks,
            "icon": f"data:image/png;base64,{self.icon}"
        }


# take in the name of a character and return a dictionary containing the character's name and a list of their perks
def get_character_info(name, debug=False):
    character_info = CharacterInfo()
    connection = sqlite3.connect('data/info.db')
    query = connection.execute('SELECT name FROM survivor_perks '
                               'WHERE associated_character =?', [name])
    results = query.fetchall()
    if results:
        character_info.alignment = 'Survivor'
    else:
        query = connection.execute('SELECT name FROM killer_perks '
                                   'WHERE associated_character =?', [name])
        results = query.fetchall()
        character_info.alignment = 'Killer'

    character_info.name = name
    character_info.perks = [i[0] for i in results]

    if debug:
        print(f"Returned: {character_info}")

    return character_info


@dataclass
class PerkInfo:
    name: str = ''
    alignment: str = ''
    associated_char: str|None = ''
    description: str = ''
    status_effects: list|None = field(default_factory=list)
    icon: str = ''

    def to_dict(self):
        return {
            "name": self.name,
            "alignment": self.alignment,
            "associated_char": self.associated_char,
            "description": self.description,
            "status_effects": self.status_effects,
            "icon": f"data:image/png;base64,{self.icon}"
        }
    def to_json(self):
        return json.dumps(self.to_dict())

def get_perk_info(perk):
    perk_info = PerkInfo()
    perk_info.name = perk

    connection = sqlite3.connect('data/info.db')
    query = connection.execute('Select * FROM survivor_perks WHERE name =?', [perk])
    try:
        match = query.fetchone()
        perk_info.alignment = 'Survivor'
    except IndexError:
        query = connection.execute('Select * FROM killer_perks WHERE name =?', [perk])
        match = query.fetchone()
        perk_info.alignment = 'Killer'

    perk_info.associated_char = match[2]
    perk_info.description = match[1]
    perk_info.status_effects = match[3]
    perk_info.icon = match[4]

    return perk_info


@dataclass
class AddonInfo:
    name: str = ''
    rarity: str = ''
    item: str = ''
    description: str = ''
    icon: str = ''

    def to_dict(self):
        return {
            "name": self.name,
            "rarity": self.rarity,
            "item": self.item,
            "description": self.description,
            "icon": f'data:image/png;base64,{self.icon}'
        }

    def to_json(self):
        return json.dumps(self.to_dict())


def get_addon_info(addon):
    addon_info = AddonInfo()
    addon_info.name = addon

    try:
        connection = sqlite3.connect('data/info.db')
        query = connection.execute('SELECT * FROM addons WHERE name =?', [addon])
        match = query.fetchone()
        addon_info.rarity = match[1]
        addon_info.item = match[2]
        addon_info.description = match[3]
        addon_info.icon = match[4]

    except Exception as e:
        print('Uncaught exception: ', e)
    return addon_info

def get_all_addons():
    connection = sqlite3.connect('data/info.db')
    cursor = connection.execute('SELECT * FROM addons')

    addons = cursor.fetchall()
    return addons


if __name__ == "__main__":
    print(get_addon_info('Battery').to_json())