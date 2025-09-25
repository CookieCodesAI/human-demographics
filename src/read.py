import numpy as np
import pandas as pd
import re
import openai
import sys

# Function to parse a line and extract name, birth year, death year
def parse_line(line):
	name_match = re.match(r'^(.*?),', line)
	name = name_match.group(1).strip() if name_match else None
	b_match = re.search(r'b\.\s*(\d{4}|\d{2} \w{3} \d{4})', line)
	d_match = re.search(r'd\.\s*(\d{4}|\d{2} \w{3} \d{4})', line)
	gender_match = re.search(r'\[CM\]\s*([mf])\s*$', line)
	birth_year = None
	death_year = None
	gender = None
	if b_match:
		birth_str = b_match.group(1)
		birth_year = int(re.search(r'(\d{4})$', birth_str).group(1))
	if d_match:
		death_str = d_match.group(1)
		death_year = int(re.search(r'(\d{4})$', death_str).group(1))
	if gender_match:
		gender = 'male' if gender_match.group(1) == 'm' else 'female'
	return name, birth_year, death_year, gender

data = []
with open('dat/data.txt', 'r') as f:
	for line in f:
		name, birth_year, death_year, gender = parse_line(line)
		if name and birth_year and death_year and gender:
			age = death_year - birth_year
			data.append([name, birth_year, death_year, age, gender])

# Create main dataframe
df = pd.DataFrame(data, columns=['name', 'birth_year', 'death_year', 'age', 'gender'])
df = df.sort_values(by='death_year')

# Split by death year
before_1950 = df[df['death_year'] < 1950]
after_1950 = df[df['death_year'] >= 1950]

if __name__ == "__main__":
	print("Males before 1950:")
	print(before_1950[before_1950['gender'] == 'male'])
	print("Females before 1950:")
	print(before_1950[before_1950['gender'] == 'female'])
	print("Males after 1950:")
	print(after_1950[after_1950['gender'] == 'male'])
	print("Females after 1950:")
	print(after_1950[after_1950['gender'] == 'female'])