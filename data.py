# this file contains all the relevant functions related to data processing and data handling
# also contains some variables related to the data sources
import pandas as pd
import unicodedata
from ollama import Client

survivor_perks = pd.read_excel('data/Perks.xlsx', sheet_name='Survivor Perks')
killer_perks = pd.read_excel("data/Perks.xlsx", sheet_name='Killer Perks')
status_effects = pd.read_excel('data/Status Effects.xlsx')


# take in the name of a character and return a dictionary containing the character's name and a list of their perks
def get_character_perks(name, debug=False):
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

    # debugging statement
    if debug:
        print(f"Returned: {result_dict}")

    return result_dict


# take in the name of a perk and return the description of the perk along with context relating to any status effects
# mentioned by the perk's description
def get_perk_description(perk_name, debug=False):

    try:
        context_list = []
        result_dict = {
            "Description": "",
            "Uniqueness": "",
            "Context": context_list
        }

        # look in Survivor perks
        for _, perk in survivor_perks.iterrows():
            if perk_name == perk.Name:
                # check if the perk is unique or not
                if pd.isna(perk['Associated Character']):
                    result_dict['Uniqueness'] = 'generic'
                else:
                    result_dict['Uniqueness'] = 'unique'

                # check if the perk's description mentions any known status effects
                # TODO: actually append things to the list
                """
                for i in status_effects.get('Name').tolist():
                    if i in perk.Description.lower():
                        context_list.append(status_effects.get('Description'))
                """
                result_dict["Description"] = unicodedata.normalize("NFKD", perk.Description)
        # look in Killer perks next
        for _, perk in killer_perks.iterrows():
            if perk_name == perk.Name:
                if pd.isna(perk['Associated Character']):
                    result_dict['Uniqueness'] = 'generic'
                else:
                    result_dict['Uniqueness'] = 'unique'
                result_dict["Description"] = unicodedata.normalize("NFKD", perk.Description),
        if debug:
            print(f'Returned: {result_dict}')
        # if it's still empty, it means the lookup failed
        if result_dict == {
            "Description": "",
            "Uniqueness": "",
            "Context": []
        }:
            raise KeyError
        else:
            return result_dict
    except KeyError:
        print(f'[debug] Failed to retrieve perk info for {perk_name}')
        return f'[debug] Failed to retrieve perk info for {perk_name}'

# send a request to LLaMa 3.2
def send_ai_request(prompt):
    try:
        client = Client(host='http://127.0.0.1:11434')
        response = client.chat(model='llama3.2', messages=[
            {
                "role": "user",
                "content": prompt
            },
        ],)

        return response['message']['content']
    except ConnectionError:
        return "Unable to connect to LLaMa."