# this file contains all the relevant functions related to data processing and data handling
# also contains some variables related to the data sources
import pandas as pd
import unicodedata

survivor_perks = pd.read_excel('data/Perks.xlsx', sheet_name='Survivor Perks')
killer_perks = pd.read_excel("data/Perks.xlsx", sheet_name='Killer Perks')
status_effects = pd.read_excel('data/Status Effects.xlsx')


# take in the name of a character and return a dictionary containing the character's name and a list of their perks
def get_unique_perks(name, debug=False):
    perk_list = []
    result_dict = {
        name: perk_list,
        'alignment': None
    }

    # Assuming 'survivor_perks' and 'killer_perks' are predefined DataFrames
    try:
        # Try Survivor perks first
        for _, perk in survivor_perks.iterrows():
            if name == perk['Associated Character']:
                perk_list.append(perk['Name'])
                result_dict['alignment'] = 'Survivor'

        # If no survivor perks found, try Killer perks
        if not perk_list:
            for _, perk in killer_perks.iterrows():
                if name == perk['Associated Character']:
                    perk_list.append(perk['Name'])
                    result_dict['alignment'] = 'Killer'

    except KeyError as e:
        print(f"KeyError: {e}.")
    except Exception as e:
        print(f"Unhandled error: {e}")

    # debugging :D
    if debug:
        print(f"Returned: {result_dict}")

    return result_dict


# take in the name of a perk and return the description of the perk
def get_perk_description(perk_name):
    try:
        context = []
        uniqueness = None

        # look in Survivor perks
        for _, perk in survivor_perks.iterrows():
            if perk_name == perk.Name:
                # check if the perk is unique or not
                if pd.isna(perk['Associated Character']):
                    uniqueness = 'generic'
                else:
                    uniqueness = 'unique'
                return {
                    perk_name: unicodedata.normalize("NFKD", perk.Description),
                    "Uniqueness": uniqueness, # TODO: implement a way to differentiate between unique and generic perks
                    "Context": context # TODO: work on adding context for status effects
                }
        # look in Killer perks next
        for _, perk in killer_perks.iterrows():
            if perk_name == perk.Name:
                if pd.isna(perk['Associated Character']):
                    uniqueness = 'generic'
                else:
                    uniqueness = 'unique'
                return {
                    perk_name: unicodedata.normalize("NFKD", perk.Description),
                    "Uniqueness": uniqueness,
                    "Context": context
                }

    except KeyError:
        print(f'[debug] Failed to retrieve perk info for {perk_name}')


# get a dictionary containing character data and return the descriptions for each perk
def character_data_to_desc(character_data):
    try:
        perk_descriptions = []
        for i in range(3):
            for perk_name in character_data.values[i]:
                perk_descriptions.append[get_perk_description(perk_name)] # TODO: create a list of descriptions
    except Exception as e:
        print(f"Unhandled exception {e}")
    return perk_descriptions
