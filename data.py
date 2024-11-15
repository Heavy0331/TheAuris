# this file contains all the relavent functions related to data processing and data handling
# also contains some of the variables related to the data sources
import pandas as pd

survivor_perks = pd.read_excel('data/Perks.xlsx', sheet_name='Survivor Perks')
killer_perks = pd.read_excel("data/Perks.xlsx", sheet_name='Killer Perks')

name_and_description = survivor_perks.set_index('Name')['Description'].to_dict()


def character_and_perks(name: str) -> dict[str, list[str]]:
    # loop through the entire DataFrame
    # and find the perks with an Associated Character field that matches the input
    perk_list = []

    for perk_name, associated_survivor in survivor_perks:
        if name == associated_survivor:
            perk_list.append(perk_name)

    return {name:perk_list}
