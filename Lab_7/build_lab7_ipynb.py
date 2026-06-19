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

add_markdown("# Lab 7: Data Manipulation (Import, Store & Export)\n**Name:** Rai Abdul Rehman\n**Environment:** Google Colab")

# TASK 1
add_markdown("### Task 1 | Extract & Inspect a CSV\nDataset: Netflix Shows")
add_code("""# I am importing the required libraries first
import pandas as pd
import numpy as np

# EXTRACT: load CSV
# I'm using utf-8 to handle special characters in movies
df = pd.read_csv('netflix_titles.csv', encoding='utf-8')

# Checking shape and basic info
print(f'Rows   : {df.shape[0]}')
print(f'Columns: {df.shape[1]}')
print(f'\\nMissing Values:\\n{df.isnull().sum()}')
print('\\nPreview:')
print(df.head(2))
""")

# TASK 2
add_markdown("### Task 2 | Clean & Standardise Data\nDataset: World Happiness")
add_code("""# Loading World Happiness data
df_happy = pd.read_csv('WHR2024.csv')

# Removing exact duplicate rows just in case
df_happy.drop_duplicates(inplace=True)

# Stripping extra spaces from country names
if 'Country name' in df_happy.columns:
    df_happy['Country name'] = df_happy['Country name'].str.strip()

# Adding a derived Happiness_Tier column
conditions = [
    df_happy['Ladder score'] >= 7.0,
    df_happy['Ladder score'].between(5.0, 6.999),
    df_happy['Ladder score'] < 5.0
]
tiers = ['High', 'Medium', 'Low']
df_happy['happiness_tier'] = np.select(conditions, tiers, default='Unknown')

df_happy.to_csv('happiness_clean.csv', index=False)
print("Cleaned World Happiness Data Exported.")
""")

# TASK 3
add_markdown("### Task 3 | Aggregate & Group\nDataset: Air Quality (India)")
add_code("""# Loading Air Quality data
df_aqi = pd.read_csv('city_day.csv', parse_dates=['Date'])

# Dropping rows where AQI is completely missing
df_aqi.dropna(subset=['AQI'], inplace=True)

# Grouping by city to find the most polluted cities on average
city_summary = df_aqi.groupby('City').agg(avg_aqi=('AQI', 'mean')).round(1).sort_values('avg_aqi', ascending=False).reset_index()

print('\\nTop 5 Most Polluted Cities:')
print(city_summary.head())
""")

# TASK 4
add_markdown("### Task 4 | Filter, Sort & Export\nDataset: E-Commerce Sales")
add_code("""# Loading Amazon Sales data
df_sales = pd.read_csv('Amazon Sale Report.csv', low_memory=False)

# Filtering for only Shipped & Delivered orders
df_delivered = df_sales[df_sales['Status'].str.lower().str.contains('shipped|delivered', na=False)]
print(f'Delivered orders count: {len(df_delivered)}')

# Filtering for B2B orders only
df_b2b = df_sales[df_sales['B2B'] == True].copy()
print(f'B2B orders count: {len(df_b2b)}')

# Exporting filtered sets
df_delivered.to_csv('sales_delivered.csv', index=False)
df_b2b.to_csv('sales_b2b.csv', index=False)
print("Slices Exported Successfully.")
""")

# TASK 5
add_markdown("### Task 5 | ETL Pipeline (Pandas equivalent of Power Query)\nDataset: FIFA 24 Players")
add_code("""# Loading FIFA Data
df_fifa = pd.read_csv('male_players.csv', low_memory=False)

# Removing blank rows
df_fifa.dropna(subset=['short_name', 'overall'], inplace=True)

# Filtering for Top Players (overall >= 75)
top_players = df_fifa[df_fifa['overall'] >= 75].copy()

# Adding a Tier column
conditions = [
    top_players['overall'] >= 88,
    top_players['overall'] >= 82,
    top_players['overall'] >= 75
]
tiers = ['Elite', 'Gold', 'Silver']
top_players['player_tier'] = np.select(conditions, tiers, default='Bronze')

# Value in millions
top_players['value_eur_millions'] = (top_players['value_eur'] / 1000000).round(2)

print(top_players[['short_name', 'overall', 'player_tier', 'value_eur_millions']].head())
""")

# TASK 6
add_markdown("### Task 6 | Missing Value Strategy\nDataset: COVID-19 Vaccinations")
add_code("""# Loading Covid data
df_vax = pd.read_csv('country_vaccinations.csv', parse_dates=['date'])

# Forward filling cumulative columns within each country
cum_cols = ['total_vaccinations', 'people_vaccinated', 'people_fully_vaccinated']
df_vax = df_vax.sort_values(['country', 'date'])
df_vax[cum_cols] = df_vax.groupby('country')[cum_cols].transform(lambda x: x.ffill())

# Filling daily_vaccinations with country-level median
# Reason: The median ignores massive outlier spikes in vaccination days compared to the mean.
df_vax['daily_vaccinations'] = df_vax.groupby('country')['daily_vaccinations'].transform(lambda x: x.fillna(x.median()))

print("Missing values handled.")
print(df_vax[['country', 'date', 'total_vaccinations', 'daily_vaccinations']].head())
""")

# TASK 7
add_markdown("### Task 7 | Date-Time Manipulation\nDataset: NYC Yellow Taxi")
add_code("""# Loading Taxi Data
df_taxi = pd.read_csv('train_distance_matrix.csv', parse_dates=['pickup_datetime'])

# Extracting hour and day of week
df_taxi['pickup_hour'] = df_taxi['pickup_datetime'].dt.hour
df_taxi['pickup_day_name'] = df_taxi['pickup_datetime'].dt.day_name()

# Finding busiest hour
busiest_hour = df_taxi['pickup_hour'].value_counts().idxmax()
print(f"The busiest hour for NYC Taxis is: {busiest_hour}:00")
""")

# TASK 8
add_markdown("### Task 8 | Merge Multiple CSVs\nDataset: Global Superstore")
add_code("""# Loading the 3 separate CSV files
df_orders = pd.read_csv('Orders.csv', encoding='latin-1')
df_returns = pd.read_csv('Returns.csv', encoding='latin-1')
df_people = pd.read_csv('People.csv', encoding='latin-1')

# Fixing column names
order_col = 'Order ID' if 'Order ID' in df_orders.columns else 'Order.ID'

# Merging Orders with Returns
df_merged = pd.merge(df_orders, df_returns, on=order_col, how='left')

# Filling NaN with 'No' for items not returned
if 'Returned' in df_merged.columns:
    df_merged['Returned'] = df_merged['Returned'].fillna('No')

# Merging with People based on Region
reg_col = 'Region' if 'Region' in df_merged.columns else [c for c in df_merged.columns if 'reg' in c.lower()][0]
df_final = pd.merge(df_merged, df_people, on=reg_col, how='left')

print("All tables merged successfully.")
print(df_final.head(2))
""")

# TASK 9
add_markdown("### Task 9 | Pivot & Reshape\nDataset: Crop Yield")
add_code("""# Loading Crop Yield data
df_crop = pd.read_csv('crop_yield.csv')

# Creating a pivot table: average yield by Crop and Season
# Assuming columns 'Crop', 'Season', 'Yield' exist in some casing
crop_col = 'Crop' if 'Crop' in df_crop.columns else 'crop'
season_col = 'Season' if 'Season' in df_crop.columns else 'season'
yield_col = 'Yield' if 'Yield' in df_crop.columns else 'yield'

pivot = pd.pivot_table(df_crop, index=crop_col, columns=season_col, values=yield_col, aggfunc='mean').round(2)

print("Crop Yield Pivot Table:")
print(pivot.head())
""")

# TASK 10
add_markdown("### Task 10 | Capstone ETL Pipeline\nDataset: Student Performance")
add_code("""# Extract
df_exams = pd.read_csv('exams.csv')

# Transform
# Converting test prep course to boolean
if 'test preparation course' in df_exams.columns:
    df_exams['prep_completed'] = df_exams['test preparation course'].apply(lambda x: 1 if x == 'completed' else 0)

# Creating total score
score_cols = [c for c in df_exams.columns if 'score' in c.lower()]
df_exams['total_score'] = df_exams[score_cols].sum(axis=1)

# Load
df_exams.to_csv('students_clean.csv', index=False)
print("Capstone pipeline complete. File saved as students_clean.csv.")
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

with open('Lab_7.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print('Lab_7.ipynb generated successfully.')
