import os
import re


perk_filenames = filter(lambda x: x.endswith('.png'), sorted(os.listdir('/Users/danielunderwood/PycharmProjects/TheAuris/static/img/perk/killer')))
for name in perk_filenames:
    clean_name = name.replace('.png', '')
    split_name = re.split(r'(?=[A-Z])', clean_name)
    
    for token in range(len(split_name)):
        corrected_tokens = {
            'If': 'if',
            'The': 'the',
            'Hex': 'Hex:',
            'Of': 'of',
            'Hook': 'Hook:',
        }
        if split_name[token] == 'The':
            split_name[token] = split_name[token].lower()
        elif split_name[token] == 'Hex':
            split_name[token] = 'Hex:'
        elif split_name[token] == 'Of':
            split_name[token] = split_name[token].lower()
        elif split_name[token] == 'Hook':
            split_name[token] = 'Hook:'
        elif split_name[token] == 'And':
            split_name[token] = split_name[token].lower()
        elif split_name[token] == 'A':
            split_name[token] = split_name[token].lower()
        elif split_name[token] == 'In':
            split_name[token] = split_name[token].lower()
        elif split_name[token] == 'To':
            split_name[token] = split_name[token].lower()
        else:
            split_name[token] = split_name[token].capitalize()
    # split_name = ' '.join(split_name)
    print(split_name)
