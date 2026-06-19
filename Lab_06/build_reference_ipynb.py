import json

cells = []

def add_markdown(text):
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.split('\n')]
    })

def add_code(text):
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in text.split('\n')]
    })

# Add header
add_markdown("# Lab 6: Master Reference Guide\n**The Architect's Rosetta Stone**\nThis notebook contains the raw code AND the business logic translation for future portfolio projects.")

# TASK 6 & 15 (Pivot Tables)
add_markdown("### 1. The 'Squish 10,000 Rows into a Summary' Move (Pivot Table)\n**Tasks used in:** Task 6 & Task 15\n\n**The Business Logic:** When you have 50,000 rows of individual supermarket transactions, the CEO cannot read it. You will use `pivot_table` to instantly squish those 50,000 rows into a tiny 4x4 summary table showing exactly how much revenue came from Lahore vs. Karachi. It is the fastest way to find the story in the data.")
add_code("""# Example from Task 6: Summarizing Sales by Region and Category
df6 = pd.read_csv('Datasets/superstore_sales.csv')
pivot_sales = df6.pivot_table(values='Sales', index='Region', columns='Category', aggfunc='sum')
print(pivot_sales)
""")

# TASK 11 (JSON Flattening)
add_markdown("### 2. The 'Flatten the Modern Web' Move (JSON Normalize)\n**Tasks used in:** Task 11\n\n**The Business Logic:** When you pull data from a modern API (like LinkedIn job postings or an HR software backend like PakVentures), it doesn't come in neat Excel rows. It comes in nested JSON (dictionaries inside dictionaries). If you don't use `json_normalize` to flatten it, you can't load it into Power BI. This is what separates modern analysts from 1990s spreadsheet workers.")
add_code("""# Example from Task 11: Flattening nested 'attributes'
df11 = pd.read_json('Datasets/yelp_businesses.json', lines=True)
flattened_attrs = pd.json_normalize(df11['attributes'])
df11 = pd.concat([df11.drop(columns=['attributes']), flattened_attrs], axis=1)
print(df11.head())
""")

# TASK 12 (Binning)
add_markdown("### 3. The 'Group People into Generations' Move (Binning)\n**Tasks used in:** Task 12\n\n**The Business Logic:** In your HR EDA, you don't care that an employee is exactly 24 or 27 years old. You care about *generations*. You will use `pd.cut()` to group ages into `[18-25]`, `[26-35]`, and `[36+]`. Then you can tell the CEO: 'Your turnover problem is entirely restricted to the 18-25 age bracket.'")
add_code("""# Example from Task 12: Grouping continuous math scores into letter grades
df12 = pd.read_csv('Datasets/student_performance.csv')
df12['Grade'] = pd.cut(df12['math score'], bins=[0, 59, 69, 79, 89, 100], labels=['F', 'D', 'C', 'B', 'A'])
print(df12[['math score', 'Grade']].head())
""")

# TASK 13 (String Replace)
add_markdown("### 4. The 'Fix the Broken Text' Move (Regex / String Replace)\n**Tasks used in:** Task 13\n\n**The Business Logic:** In your HR EDA dataset, a lazy manager might type an employee's salary as `PKR 45,000` instead of `45000`. You cannot do math on letters. You will use `.str.replace()` to strip the 'PKR' and the comma, and `.astype(float)` to turn it into a real number so you can calculate the financial bleed of turnover.")
add_code("""# Example from Task 13: Removing dollar signs and commas
df13 = pd.read_csv('Datasets/googleplaystore.csv')
df13['Installs'] = df13['Installs'].str.replace(r'[+,]', '', regex=True).astype(int)
df13['Price'] = df13['Price'].str.replace('$', '', regex=False).astype(float)
print(df13.head())
""")

# TASK 15 (Merging)
add_markdown("### 5. The 'Connect the Geopolitical Dots' Move (Merge)\n**Tasks used in:** Task 5 & Task 15\n\n**The Business Logic:** This is the Python version of Excel's `VLOOKUP`. In your FMCG project, you might have one table with `Unity Foods` and their `Ad Spend`, and a totally separate government table showing `Inflation Rates` for that month. You will use `pd.merge()` to lock those two tables together so you can prove that when Inflation spiked, Unity's Ad Spend dropped.")
add_code("""# Example from Task 15: Joining the accidents table with the states reference table
df15_2022 = pd.read_csv('Datasets/accidents_2022.csv')
states_ref = pd.read_csv('Datasets/states_ref.csv')
merged_df = pd.merge(df15_2022, states_ref, left_on='State', right_on='Code', how='left')
print(merged_df)
""")


notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "codemirror_mode": {"name": "ipython", "version": 3},
            "file_extension": ".py",
            "mimetype": "text/x-python",
            "name": "python",
            "nbconvert_exporter": "python",
            "pygments_lexer": "ipython3",
            "version": "3.8.10"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

with open('Lab_6_Master_Reference.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print('Master Reference Notebook generated successfully.')
