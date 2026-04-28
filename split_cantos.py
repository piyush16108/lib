import json
from collections import defaultdict
import os

# 1. Define the input file name
input_filename = 'sb_hindi.json'

print(f"Loading data from {input_filename}...")

# 2. Open and load the master JSON file
# Using utf-8 encoding is crucial for Hindi characters
with open(input_filename, 'r', encoding='utf-8') as file:
    data = json.load(file)

# 3. Create a dictionary to group verses by canto
canto_dict = defaultdict(list)

for item in data:
    # Safely extract the canto number from the verse dictionary
    verse_info = item.get('verse', {})
    canto_number = verse_info.get('canto')
    
    if canto_number is not None:
        canto_dict[canto_number].append(item)
    else:
        # Just in case there are entries without a canto defined
        canto_dict['unknown'].append(item)

# 4. Save each group into its own JSON file
print("Separating files canto-wise...")

for canto, verses in canto_dict.items():
    output_filename = f'canto_{canto}.json'
    
    with open(output_filename, 'w', encoding='utf-8') as outfile:
        # ensure_ascii=False ensures that Hindi text isn't converted to unicode escape sequences like \u0905
        json.dump(verses, outfile, ensure_ascii=False, indent=4)
        
    print(f"Created: {output_filename} with {len(verses)} entries.")

print("Process completed successfully!")
