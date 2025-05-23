import os
import re
import csv
import base64
import sqlite3

perk_filenames = filter(lambda x: x.endswith('.png'), sorted(os.listdir('/Users/danielunderwood/PycharmProjects/TheAuris/static/img/perk/killer')))
connection = sqlite3.connect('/Users/danielunderwood/PycharmProjects/TheAuris/data/info.db')
table = input('Enter table name to update:').strip()

corrected_tokens = {
    'If': 'if',
    'The': 'the',
    'Hex': 'Hex:',
    'Of': 'of',
    'Hook': 'Hook:',
    'A': 'a',
    'In': 'in',
    'To': 'to'
}

for name in perk_filenames:

    clean_name = name.replace('.png', '')
    split_name = re.split(r'(?=[A-Z])', clean_name)

    perk_image = open(name, 'rb')
    encoded = base64.b64encode(perk_image.read()).decode('ascii')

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

    final_name = " ".join(final_tokens)

    with open('output.csv', 'a') as file:
        writer = csv.writer(file)
        writer.writerow([name, final_name])

    connection.execute(f'UPDATE {table} SET icon = ? WHERE name = ?', (encoded, final_name))
    print(f'Updated perk {final_name} with {encoded}')
connection.commit()
connection.close()

print('Perk Icons successfully updated.')