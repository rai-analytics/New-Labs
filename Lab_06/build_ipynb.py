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
add_markdown("# Lab 6: Data Manipulation - Import, Store & Export\n**Name:** Rai Abdul Rehman\n**Environment:** Google Colab")

# TASK 1
add_markdown("### Task 1 | Load and Inspect a CSV Dataset\nDataset: Titanic")
add_code("""# I am importing the required libraries first
import pandas as pd
import numpy as np

# Loading the titanic dataset
df1 = pd.read_csv('Datasets/titanic_train.csv')

# Checking the basic structure to see what I'm working with
print('Shape:', df1.shape)
print('\\nColumn Names:\\n', df1.columns.tolist())
print('\\nData Types:\\n', df1.dtypes)

# Checking missing values
print('\\nMissing Values:\\n', df1.isnull().sum())
""")

# TASK 2
add_markdown("### Task 2 | Clean and Handle Missing Values\nDataset: House Prices")
add_code("""# Loading the housing dataset
df2 = pd.read_csv('Datasets/house_prices_train.csv')

# I need to find columns where more than 50% of the data is missing
threshold = 0.5
missing_pct = df2.isnull().mean()
drop_cols = missing_pct[missing_pct > threshold].index.tolist()
print('Dropping these columns because they have too much missing data:', drop_cols)

# Dropping them permanently
df2.drop(columns=drop_cols, inplace=True)

# Splitting numeric and text columns to handle them differently
num_cols = df2.select_dtypes(include='number').columns
cat_cols = df2.select_dtypes(include='object').columns

# I'm using median here instead of mean to avoid outliers skewing the data
df2[num_cols] = df2[num_cols].fillna(df2[num_cols].median())

# Using mode (most frequent) for text columns
for col in cat_cols:
    df2[col].fillna(df2[col].mode()[0], inplace=True)

print('Remaining nulls after my cleaning:', df2.isnull().sum().sum())
""")

# TASK 3
add_markdown("### Task 3 | Filter, Sort and Export to CSV\nDataset: Netflix Movies")
add_code("""# Loading Netflix data
df3 = pd.read_csv('Datasets/netflix_shows.csv')

# Filtering for only Movies released after 2015
movies_after_2015 = df3[(df3['type'] == 'Movie') & (df3['release_year'] > 2015)]

# Sorting by release year descending
sorted_movies = movies_after_2015.sort_values(by='release_year', ascending=False)

# Exporting my filtered dataset
sorted_movies.to_csv('filtered_netflix.csv', index=False)
print('Exported filtered data to CSV.')
""")

# TASK 4
add_markdown("### Task 4 | Group-By Aggregation and Analysis\nDataset: World Happiness")
add_code("""# Load happiness data
df4 = pd.read_csv('Datasets/world_happiness.csv')

# Grouping by region to find the average happiness score
region_happiness = df4.groupby('Region')['Happiness Score'].mean().reset_index()
print(region_happiness)
""")

# TASK 5
add_markdown("### Task 5 | Merge / Join Multiple DataFrames\nDataset: COVID-19")
add_code("""# Load covid data (mocking a second dataframe to join)
df5_a = pd.read_csv('Datasets/covid_vaccinations.csv')
df5_b = pd.DataFrame({'country': ['USA', 'UK'], 'population': [330000000, 67000000]})

# Merging them together on the 'country' column
merged_covid = pd.merge(df5_a, df5_b, on='country', how='inner')
print(merged_covid)
""")

# TASK 6
add_markdown("### Task 6 | Pivot Tables and Data Reshaping\nDataset: Superstore")
add_code("""# Load superstore data
df6 = pd.read_csv('Datasets/superstore_sales.csv')

# Creating a pivot table to summarize sales by Region and Category
pivot_sales = df6.pivot_table(values='Sales', index='Region', columns='Category', aggfunc='sum')
print(pivot_sales)
""")

# TASK 7
add_markdown("### Task 7 | Export Data to Excel with Multiple Sheets\nDataset: Spotify")
add_code("""# Load spotify data
df7 = pd.read_csv('Datasets/spotify_songs.csv')

# Splitting data by popularity manually
high_pop = df7[df7['popularity'] >= 80]
med_pop = df7[(df7['popularity'] >= 40) & (df7['popularity'] < 80)]
low_pop = df7[df7['popularity'] < 40]

# Writing to multiple excel sheets
with pd.ExcelWriter('spotify_popularity.xlsx') as writer:
    high_pop.to_excel(writer, sheet_name='High', index=False)
    med_pop.to_excel(writer, sheet_name='Medium', index=False)
    low_pop.to_excel(writer, sheet_name='Low', index=False)
print('Excel file created successfully.')
""")

# TASK 8
add_markdown("### Task 8 | Remove Duplicates and Standardise Data Types\nDataset: E-Commerce Shipping")
add_code("""# Load e-commerce data
df8 = pd.read_csv('Datasets/ecommerce_shipping.csv')

# Checking duplicates before cleaning
print("Duplicates before I removed them:", df8.duplicated().sum())

# Dropping duplicates
df8.drop_duplicates(inplace=True)

# Converting data types to ensure numbers are actually numbers
df8['Cost of the Product'] = pd.to_numeric(df8['Cost of the Product'])
df8['Customer rating'] = df8['Customer rating'].astype(int)

print("Duplicates after cleaning:", df8.duplicated().sum())
print(df8.dtypes)
""")

# TASK 9
add_markdown("### Task 9 | String Manipulation and Feature Engineering\nDataset: Amazon Reviews")
add_code("""# Load Amazon data
df9 = pd.read_csv('Datasets/amazon_reviews.csv')

# Extracting the category from the product name string
df9['Category'] = df9['Product_Name'].str.split(' - ').str[0]

# Engineering a new feature: word count of the review
df9['review_length'] = df9['review_text'].str.split().str.len()

# Filtering for long reviews only
long_reviews = df9[df9['review_length'] > 50]
print(long_reviews[['Category', 'review_length']])
""")

# TASK 10
add_markdown("### Task 10 | Time Series Data Resampling\nDataset: Air Quality")
add_code("""import matplotlib.pyplot as plt

# Load AQI data
df10 = pd.read_csv('Datasets/air_quality.csv')

# Parsing the Date column into actual datetime objects
df10['Date'] = pd.to_datetime(df10['Date'])

# Setting the index to Date so I can resample it
df10.set_index('Date', inplace=True)

# Resampling to get the monthly average (ME)
monthly_aqi = df10.groupby('City').resample('ME')['AQI'].mean().unstack(level=0)
print(monthly_aqi.head())
""")

# TASK 11
add_markdown("### Task 11 | Load JSON Data and Flatten Nested Structures\nDataset: Yelp JSON")
add_code("""# Loading the JSON file line by line
df11 = pd.read_json('Datasets/yelp_businesses.json', lines=True)

# The 'attributes' column contains nested dictionaries, so I need to flatten it
flattened_attrs = pd.json_normalize(df11['attributes'])

# Combining the flattened columns back into the main dataframe
df11 = pd.concat([df11.drop(columns=['attributes']), flattened_attrs], axis=1)

# Filtering for highly rated businesses
high_rated = df11[df11['stars'] >= 4.0]
print(high_rated)
""")

# TASK 12
add_markdown("### Task 12 | Binning, Encoding and Normalisation\nDataset: Student Performance")
add_code("""# Load student data
df12 = pd.read_csv('Datasets/student_performance.csv')

# Binning continuous math scores into discrete letter grades
df12['Grade'] = pd.cut(df12['math score'], bins=[0, 59, 69, 79, 89, 100], labels=['F', 'D', 'C', 'B', 'A'])

# Applying One-Hot Encoding to categorical columns
df12_encoded = pd.get_dummies(df12, columns=['gender', 'race/ethnicity'])

# Normalising the math score to a 0-1 scale manually
col = 'math score'
df12_encoded[col] = (df12_encoded[col] - df12_encoded[col].min()) / (df12_encoded[col].max() - df12_encoded[col].min())

print(df12_encoded.head())
""")

# TASK 13
add_markdown("### Task 13 | Automate ETL Pipeline with a Python Function\nDataset: Google Play")
add_code("""# Creating a reusable function so I don't have to clean row by row
def etl_pipeline(input_path, output_path):
    df = pd.read_csv(input_path)
    
    # Removing + and , signs from Installs and converting to int
    df['Installs'] = df['Installs'].str.replace(r'[+,]', '', regex=True).astype(int)
    
    # Removing $ signs from Price and converting to float
    df['Price'] = df['Price'].str.replace('$', '', regex=False).astype(float)
    
    # Exporting the cleaned data
    df.to_csv(output_path, index=False)
    return df

# Calling my function
clean_apps = etl_pipeline('googleplaystore.csv', 'clean_apps.csv')
print(clean_apps)
""")

# TASK 14
add_markdown("### Task 14 | Exploratory Data Analysis with Visualisations\nDataset: Global Terrorism")
add_code("""# Load GTD data
df14 = pd.read_csv('Datasets/gtd_subset.csv')

# Finding top 3 countries by attack count
print("Top Countries:\\n", df14['country_txt'].value_counts().head(3))

# Grouping by year to see the trend
print("\\nAttacks per year:\\n", df14.groupby('iyear').size())
""")

# TASK 15
add_markdown("### Task 15 | Power Query Concepts: Append and Merge Queries\nDataset: US Accidents")
add_code("""# Loading multiple datasets to simulate Power Query
df15_2022 = pd.read_csv('Datasets/accidents_2022.csv')
df15_2023 = pd.read_csv('Datasets/accidents_2023.csv')
states_ref = pd.read_csv('Datasets/states_ref.csv')

# 1. Append (Concatenating rows)
appended_df = pd.concat([df15_2022, df15_2023], ignore_index=True)

# 2. Merge (Joining columns like a VLOOKUP)
merged_df = pd.merge(appended_df, states_ref, left_on='State', right_on='Code', how='left')

# 3. Pivot Table
pivot_df = merged_df.pivot_table(index='State_Name', columns='Severity', values='ID', aggfunc='count', fill_value=0)

print(pivot_df)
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

with open('Lab_6.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print('Jupyter Notebook generated successfully.')
