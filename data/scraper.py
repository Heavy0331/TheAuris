# Copyright 2025 Daniel Underwood

# this is a very, VERY basic parser that requests the content of the Module:Datatable/loadout page
# of the Dead by Daylight wiki and then writes it to a file

import requests
import os


def scrape_module(module: str) -> None:
    output_path = "./out/" + module.lower().replace("/", "-") + ".txt"
    if os.path.exists(output_path):
        print(f"Already scraped {module}!")
    else:
        print(f"Scraping {module}...")
        resp = requests.get(
            "https://deadbydaylight.wiki.gg/api.php",
            headers={
                "User-Agent": "TheAurisDataUpdater/0.1 (https://heavy0331.com/the_auris/; underthewood34@gmail.com) auris-scraper/0.1",
            },
            params={
                "action": "parse",
                "page": module,
                "prop": "wikitext",
                "format": "json",
                "formatversion": "2",
            },
            timeout=30,
        )
        resp.raise_for_status()
        raw_table = resp.json()["parse"]["wikitext"]
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(raw_table)
        print("Done.")


if __name__ == "__main__":
    scrape_module("Module:Datatable")
    scrape_module("Module:Datatable/Various")
    scrape_module("Module:Datatable/Loadout")
    scrape_module("Module:Datatable/Loadout/Descriptions")
    scrape_module("Module:Various")
