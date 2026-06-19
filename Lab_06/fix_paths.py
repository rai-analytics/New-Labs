import re

with open('build_ipynb.py', 'r') as f:
    content = f.read()

# Replace read_csv paths
content = re.sub(r"pd\.read_csv\('([a-zA-Z0-9_]+\.csv)'\)", r"pd.read_csv('Datasets/\1')", content)

# Replace read_json paths
content = re.sub(r"pd\.read_json\('([a-zA-Z0-9_]+\.json)'", r"pd.read_json('Datasets/\1'", content)

with open('build_ipynb.py', 'w') as f:
    f.write(content)

print('Updated build_ipynb.py')
