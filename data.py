# this file contains all the relevant functions related to data processing and data handling
# also contains some variables related to the data sources
import pandas as pd

survivor_perks = pd.read_excel('data/Perks.xlsx', sheet_name='Survivor Perks')
killer_perks = pd.read_excel("data/Perks.xlsx", sheet_name='Killer Perks')

name_and_description = survivor_perks.set_index('Name')['Description'].to_dict()


def get_perks(name: str) -> dict[str, list[str]]:
    perk_list = []

    # Assuming 'survivor_perks' and 'killer_perks' are predefined DataFrames
    try:
        # Try Survivor perks first
        for perk_index, perk in survivor_perks.iterrows():
            if name == perk['Associated Character']:
                perk_list.append(perk['Name'])

        # If no survivor perks found, try Killer perks
        if not perk_list:
            for perk_index, perk in killer_perks.iterrows():
                if name == perk['Associated Character']:
                    perk_list.append(perk['Name'])

    except KeyError as e:
        print(f"KeyError: {e}. Make sure the DataFrames have the expected columns.")

    return {name: perk_list}
