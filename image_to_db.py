import os
import base64
import csv
import re

images = {}
for image in filter(lambda x: x.endswith('.png'), os.listdir('.')):
    with open(image, 'rb') as file:
        encoded = base64.b64encode(file.read()).decode('ascii')
        images[image.strip('.png')] = encoded


# write each record to a tsv file
with open('items.tsv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter='\t')
    for name, icon in images.items():
        print(f'Processing {name}')
        item_type = input("Type: ")
        lines = []
        print("Enter your text (type 'EOF' on a line by itself to finish):")

        while True:
            line = input()
            if line.strip() == "EOF":
                break
            # Remove anything starting with 'Icon' on that line
            cleaned_line = re.sub(r'Icon.*', '', line).strip()
            if cleaned_line:
                lines.append(cleaned_line)
        item_desc = " ".join(lines)
        item_rarity = input("Rarity: ")
        writer.writerow([name, item_type, item_desc, item_rarity, icon])