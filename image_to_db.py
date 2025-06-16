import os
import re
import csv
import base64
import sqlite3

perk_filenames = filter(lambda x: x.endswith('.png'), sorted(os.listdir('/Users/danielunderwood/PycharmProjects/TheAuris/static/img/addon/flashlight')))
connection = sqlite3.connect('/Users/danielunderwood/PycharmProjects/TheAuris/data/info.db')
table = input('Enter table name to update: ').strip()

corrected_tokens = {
    'If': 'if',
    'The': 'the',
    'Hex': 'Hex:',
    'Of': 'of',
    'Hook': 'Hook:',
    'A': 'a',
    'In': 'in',
    'To': 'to',
    'Invocation': 'Invocation:',
    'Boon': 'Boon:',
    'Teamwork': 'Teamwork:',
    'Were': 'We\'re',
    'Well': 'We\'ll',
    'And': 'and',
    'Detectives': 'Detective\'s',
    'Is': 'is',
    'Plunderers': 'Plunderer\'s',
}

for name in perk_filenames:

    clean_name = name.replace('.png', '')
    split_name = re.split(r'(?=[A-Z])', clean_name)

    perk_image = open(name, 'rb')
    encoded = base64.b64encode(perk_image.read()).decode('ascii')
    if '-' in clean_name:
        final_name = clean_name.title()
    else:
        final_tokens = []
        for token in split_name:
            token = token.strip()
            if not token:
                continue

            normalized_token = token.title()

            if normalized_token in corrected_tokens:
                final_tokens.append(corrected_tokens[normalized_token])
            else:
                final_tokens.append(normalized_token)
        if "-" in final_tokens:
            final_name = "".join(final_tokens)
        else:
            final_name = " ".join(final_tokens)

    connection.execute(f'UPDATE {table} SET icon = ? WHERE name = ?', (encoded, final_name))
    print(f'Updated perk {final_name}')
        
    
# check if some perks failed to update
update_did_fail = connection.execute(f'SELECT name FROM {table} WHERE icon IS NULL').fetchall()
if len(update_did_fail) > 0:
    with open('failed.csv', 'a') as file:
        writer = csv.writer(file)
        for row in update_did_fail:
            writer.writerow(row)

connection.commit()
connection.close()

print('Perk Icons successfully updated.')