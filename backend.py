# this file contains all the relevant functions related to data processing and data handling
# also contains some variables related to the data sources (the model)
import pandas as pd
import unicodedata
from ollama import Client
from dataclasses import dataclass, field

survivor_perks = pd.read_excel('data/Perks.xlsx', sheet_name='Survivor Perks')
killer_perks = pd.read_excel("data/Perks.xlsx", sheet_name='Killer Perks')
status_effects = pd.read_excel('data/Status Effects.xlsx')

@dataclass
class CharacterInfo:
    name: str  = ''
    perks: list[str] = field(default_factory=list)
    alignment: str = ''

    def __str__(self):
        return f'A {self.alignment} named {self.name} with the perks {self.perks}'


# take in the name of a character and return a dictionary containing the character's name and a list of their perks
def get_character_info(name, debug=False):
    character_info = CharacterInfo()

    try:
        # Try Survivor perks first
        for _, perk in survivor_perks.iterrows():
            if name.title() == perk['Associated Character']:
                character_info.name = name
                character_info.perks.append(perk['Name'])
                character_info.alignment = 'Survivor'

        # If no survivor perks found, try Killer perks
        if character_info.perks == []:
            for _, perk in killer_perks.iterrows():
                if name.title() == perk['Associated Character']:
                    character_info.name = name
                    character_info.perks.append(perk['Name'])
                    character_info.alignment = 'Survivor'

    except Exception as e:
        print(f"Unhandled error: {e}")

    # debugging statement
    if debug:
        print(f"Returned: {character_info}")

    return character_info



# take in the name of a perk and return the description of the perk along with context relating to any status effects
# mentioned by the perk's description

@dataclass
class PerkInfo:
    name: str = ''
    is_unique: str = ''
    alignment: str = ''
    associated_char: str = ''
    description: str = ''
    context: list = field(default_factory=list)

    def __str__(self):
        return f'{self.name} is a {self.uniqueness} perk that belongs to {self.associated_char}'

def get_perk_info(perk_name, debug=False):
    perk_info = PerkInfo(name=perk_name)

    # Query Survivor perks
    survivor_match = survivor_perks.query("Name == @perk_name")
    if not survivor_match.empty:
        perk = survivor_match.iloc[0]  # Get the first row as a Series
        associated_character = perk['Associated Character']
        perk_info.is_unique = 'generic' if pd.isna(associated_character) else 'unique'
        perk_info.alignment = 'Survivor'
        perk_info.associated_char = associated_character
        perk_info.description = unicodedata.normalize("NFKD", perk.Description)
        perk_info.context = survivor_match['Status Effects'].iloc[0].split(', ')

    # Query Killer perks
    killer_match = killer_perks.query("Name == @perk_name")
    if not killer_match.empty:
        perk = killer_match.iloc[0]  # Get the first row as a Series
        associated_character = perk['Associated Character']
        perk_info.is_unique = 'generic' if pd.isna(associated_character) else 'unique'
        perk_info.alignment = 'Killer'
        perk_info.associated_char = associated_character
        perk_info.description = unicodedata.normalize("NFKD", perk.Description)
        perk_info.context = survivor_match['Status Effects'].iloc[0].split(', ')

    if debug:
        print(f'Returned: {perk_info}')
    
    return perk_info



# send a request to LLaMa 3.2
def send_ai_request(user_prompt, system_prompt=''):
    try:
        client = Client(host='http://127.0.0.1:11434')
        response = client.chat(model='llama3.2', messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            },
        ],)

        return response['message']['content']
    except ConnectionError:
        return "Unable to connect to LLaMa."

if __name__ == "__main__":
    print("Do not try to run this module directly.")
    exit(1)