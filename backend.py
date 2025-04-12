# this file contains all the relevant functions related to data processing and data handling
# also contains some variables related to the data sources -- this is the
import sqlite3
from dataclasses import dataclass, field

@dataclass
class CharacterInfo:
    name: str = ''
    alignment: str = ''
    perks: list = field(default_factory=list)


# take in the name of a character and return a dictionary containing the character's name and a list of their perks
def get_character_info(name, debug=False):
    character_info = CharacterInfo()
    connection = sqlite3.connect('data/info.db')
    query = connection.execute('SELECT Name FROM survivor_perks '
                               'WHERE `Associated Character` =?', [name])
    results = query.fetchall()
    if results:
        character_info.alignment = 'Survivor'
    else:
        query = connection.execute('SELECT Name FROM killer_perks '
                                   'WHERE `Associated Character` =?', [name])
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
    context: list|None = field(default_factory=list)

def get_perk_info(perk):
    perk_info = PerkInfo()
    perk_info.name = perk

    connection = sqlite3.connect('data/info.db')
    query = connection.execute('Select * FROM survivor_perks WHERE Name =?', [perk])
    try:
        match = query.fetchall()[0]
        perk_info.alignment = 'Survivor'
    except IndexError:
        query = connection.execute('Select * FROM killer_perks WHERE name =?', [perk])
        match = query.fetchall()[0]
        perk_info.alignment = 'Killer'


    perk_info.associated_char = match[3]
    perk_info.description = match[2]
    perk_info.context = match[4]

    return perk_info


if __name__ == "__main__":
    print("Do not try to run this module directly.")
    raise RuntimeError