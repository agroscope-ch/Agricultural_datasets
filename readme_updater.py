import os
import json
import pandas as pd

databases = []
target_heading = "## Available datasets"

for dimension in ['1D', '2D', '3D']:
	# Load the database.json file
	with open(os.path.join(dimension, 'database.json'), 'r') as f:
		db = json.load(f)

	db = pd.json_normalize(db['Datasets'])
	databases.append(db.to_markdown(index=False))

file_path = "README.md"
target_heading = "## Available datasets"

with open(file_path, "r", encoding="utf-8") as f:
	content = f.read()

if target_heading in content:
	base_content = content.split(target_heading)[0] + target_heading
	with open(file_path, "w", encoding="utf-8") as f:
		f.write(f"{base_content}\n")
		for i, db in enumerate(databases):
			f.write(f"### Dimension {i+1}\n")
			f.write(f"{db}\n\n")
	print("File updated successfully.")