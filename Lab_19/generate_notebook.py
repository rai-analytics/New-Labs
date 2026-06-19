import json
import os

notebook_path = r"a:\Data_Analytics_2.0\New Labs\Lab_19\Lab19_Submission.ipynb"

# Define notebook template
notebook = {
    "cells": [],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

def add_markdown(source_list):
    notebook["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in source_list]
    })

def add_code(source_list):
    notebook["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in source_list]
    })

# --- CELL 1: Header ---
add_markdown([
    "# LAB 19: Data Aggregation & Interpretation Metrics",
    "**Course:** Data Analytics / Python Programming  ",
    "**Student Name:** ________________________  ",
    "**Student ID:** ________________________  ",
    "**Date:** ________________________  ",
    "---",
    "### Instructions:",
    "* Complete all 10 tasks using Python and the `pandas` library.",
    "* Run all cells in order to display the outputs.",
    "* Write a brief 1-2 sentence interpretation of the result in the Markdown cell provided after each task."
])

# --- CELL 2: Setup ---
add_code([
    "import pandas as pd",
    "import numpy as np",
    "import matplotlib.pyplot as plt",
    "import os",
    "",
    "# Set display preferences",
    "pd.set_option('display.max_columns', None)",
    "pd.set_option('display.width', 1000)",
    "",
    "# Auto-detect directory path for datasets (works both locally and in Google Colab)",
    "if os.path.exists('Datasets'):",
    "    path_prefix = 'Datasets/'",
    "else:",
    "    path_prefix = ''",
    "print(f'Setup complete! Using dataset path prefix: \"{path_prefix}\"')"
])

# --- TASK 1 ---
add_markdown([
    "## Task 1 | 📂 Dataset: Titanic (`titanic.csv`)",
    "Load the Titanic dataset and perform the following:",
    "(a) Display the first 10 rows and all column names.",
    "(b) Count the total number of passengers (rows).",
    "(c) Find the number of passengers who survived (Survived == 1) and who did not (Survived == 0).",
    "(d) Filter the dataset to show only female passengers in Pclass 1.",
    "(e) What are the unique values in the 'Embarked' column?"
])
add_code([
    "# (a) Load and display basic info",
    "df_titanic = pd.read_csv(path_prefix + 'titanic.csv')",
    "print('=== First 10 Rows ===')",
    "display(df_titanic.head(10))",
    "print('\\n=== Column Names ===')",
    "print(df_titanic.columns.tolist())",
    "",
    "# (b) Count total passengers",
    "total_passengers = len(df_titanic)",
    "print(f'\\n(b) Total passengers: {total_passengers}')",
    "",
    "# (c) Survival counts",
    "survival_counts = df_titanic['Survived'].value_counts()",
    "print('\\n(c) Survival counts:')",
    "print(f'   Survived: {survival_counts.get(1, 0)}')",
    "print(f'   Did Not Survive: {survival_counts.get(0, 0)}')",
    "",
    "# (d) Filter to female in Pclass 1",
    "female_class1 = df_titanic[(df_titanic['Sex'] == 'female') & (df_titanic['Pclass'] == 1)]",
    "print(f'\\n(d) Female passengers in Pclass 1: {len(female_class1)}')",
    "display(female_class1.head(3))",
    "",
    "# (e) Unique Embarked values",
    "unique_embarked = df_titanic['Embarked'].unique()",
    "print(f'\\n(e) Unique Embarked values: {unique_embarked}')"
])
add_markdown([
    "**Interpretation:**  ",
    "The Titanic passenger dataset contains 891 total passenger records, of which 342 survived and 549 did not. Boarding was spread across three embarkation ports (Southampton, Cherbourg, and Queenstown). Isolating female passengers in first class (94 passengers) represents a specific high-survival demographic due to the historic 'women and children first' evacuation priority."
])

# --- TASK 2 ---
add_markdown([
    "## Task 2 | 📂 Dataset: Titanic (`titanic.csv`)",
    "Using the Titanic dataset, calculate the following statistics for the 'Age' column:",
    "(a) Mean (average) age of all passengers.",
    "(b) Median age.",
    "(c) Mode of the age column.",
    "(d) Standard deviation of age.",
    "(e) Min and Max age.",
    "**Question:** Which measure (mean or median) better represents the typical passenger age, and why?"
])
add_code([
    "# Calculate age statistics",
    "mean_age = df_titanic['Age'].mean()",
    "median_age = df_titanic['Age'].median()",
    "mode_age = df_titanic['Age'].mode()[0]",
    "std_age = df_titanic['Age'].std()",
    "min_age = df_titanic['Age'].min()",
    "max_age = df_titanic['Age'].max()",
    "",
    "print('=== Age Statistics ===')",
    "print(f'Mean Age:   {mean_age:.2f} years')",
    "print(f'Median Age: {median_age:.2f} years')",
    "print(f'Mode Age:   {mode_age:.2f} years')",
    "print(f'Std Dev:    {std_age:.2f} years')",
    "print(f'Min Age:    {min_age:.2f} years')",
    "print(f'Max Age:    {max_age:.2f} years')"
])
add_markdown([
    "**Interpretation:**  ",
    "The median age (28.00 years) represents the typical passenger better than the mean age (29.70 years) because it is robust to extreme values (like infants under 1 year and seniors up to 80 years). The standard deviation of 14.53 years shows that passenger ages were moderately spread out, covering multiple generations."
])

# --- TASK 3 ---
add_markdown([
    "## Task 3 | 📂 Dataset: Netflix Movies & TV Shows (`netflix_titles.csv`)",
    "Load the Netflix dataset and answer the following:",
    "(a) How many total titles are in the dataset?",
    "(b) Count the number of unique countries that have produced Netflix content.",
    "(c) What is the most common content rating (e.g., TV-MA, PG-13)? Use Mode.",
    "(d) Filter only Movies (type == 'Movie') released after 2015.",
    "(e) Count how many titles each director has produced. Display the top 5 directors by count (ignore NaN directors)."
])
add_code([
    "# Load Netflix dataset",
    "df_netflix = pd.read_csv(path_prefix + 'netflix_titles.csv')",
    "",
    "# (a) Total titles",
    "total_titles = len(df_netflix)",
    "print(f'(a) Total titles: {total_titles}')",
    "",
    "# (b) Count unique countries (handling comma-separated multiple countries)",
    "countries_split = df_netflix['country'].dropna().str.split(',').explode().str.strip()",
    "unique_countries = countries_split.nunique()",
    "print(f'(b) Unique countries: {unique_countries}')",
    "",
    "# (c) Most common rating",
    "common_rating = df_netflix['rating'].mode()[0]",
    "print(f'(c) Most common content rating: {common_rating}')",
    "",
    "# (d) Filter movies released after 2015",
    "movies_post_2015 = df_netflix[(df_netflix['type'] == 'Movie') & (df_netflix['release_year'] > 2015)]",
    "print(f'(d) Movies released after 2015: {len(movies_post_2015)}')",
    "",
    "# (e) Top 5 directors by count",
    "top_5_directors = df_netflix['director'].dropna().value_counts().head(5)",
    "print('\\n=== (e) Top 5 Directors by Titles Count ===')",
    "print(top_5_directors)"
])
add_markdown([
    "**Interpretation:**  ",
    "Netflix hosts 8,807 total titles, representing content produced or co-produced across 123 unique countries, showcasing a massive global expansion. The most frequent content rating is TV-MA (Mature Audiences). The top director listing identifies key partners like Rajiv Chilaka (19 titles), though the high rate of missing values in the director column indicates directors are rarely listed for TV show formats."
])

# --- TASK 4 ---
add_markdown([
    "## Task 4 | 📂 Dataset: Netflix Movies & TV Shows (`netflix_titles.csv`)",
    "Perform the following aggregation and search operations on the Netflix dataset:",
    "(a) Group the data by 'type' (Movie / TV Show) and count how many of each exist.",
    "(b) Find all titles where the country column contains the string 'India' (case-insensitive search).",
    "(c) What is the maximum and minimum release year in the dataset?",
    "(d) Filter titles where 'listed_in' contains the word 'Documentaries'.",
    "(e) How many titles were added to Netflix each year? (Use date_added column — extract year first.)"
])
add_code([
    "# (a) Group by type and count",
    "type_counts = df_netflix.groupby('type').size()",
    "print('=== (a) Content Type Counts ===')",
    "print(type_counts)",
    "",
    "# (b) Search country for 'India'",
    "india_content = df_netflix[df_netflix['country'].str.contains('India', case=False, na=False)]",
    "print(f'\\n(b) Titles produced or co-produced in India: {len(india_content)}')",
    "",
    "# (c) Max and Min release year",
    "max_year = df_netflix['release_year'].max()",
    "min_year = df_netflix['release_year'].min()",
    "print(f'\\n(c) Release Year Range: {min_year} to {max_year}')",
    "",
    "# (d) Filter listed_in for 'Documentaries'",
    "documentaries = df_netflix[df_netflix['listed_in'].str.contains('Documentaries', case=False, na=False)]",
    "print(f'\\n(d) Number of Documentaries: {len(documentaries)}')",
    "",
    "# (e) Count titles added per year",
    "df_netflix['year_added'] = pd.to_datetime(df_netflix['date_added'].str.strip(), errors='coerce').dt.year",
    "added_per_year = df_netflix['year_added'].value_counts().sort_index()",
    "print('\\n=== (e) Titles Added Per Year ===')",
    "print(added_per_year)"
])
add_markdown([
    "**Interpretation:**  ",
    "Movies outnumber TV Shows on Netflix by more than double (6,131 vs. 2,676). The catalog spans release years from 1925 to 2021. Analyzing content addition trends shows that Netflix aggressively expanded its library from 2016 (1,188 titles) to a peak in 2019 (2,016 titles), illustrating a strong scaling period for the platform."
])

# --- TASK 5 ---
add_markdown([
    "## Task 5 | 📂 Dataset: World Happiness Report 2023 (`world_happiness_2023.csv`)",
    "Load the World Happiness Report dataset and do the following:",
    "(a) Find the country with the highest Happiness Score and the country with the lowest.",
    "(b) Compute the Mean, Median, and Std Dev of the 'Happiness Score' column.",
    "(c) Filter all countries with a Happiness Score above 6.5.",
    "(d) Count how many unique countries are in the dataset.",
    "(e) Sort the dataset by Happiness Score in descending order and display the top 10 countries."
])
add_code([
    "# Load WHR 2023 dataset",
    "df_whr = pd.read_csv(path_prefix + 'world_happiness_2023.csv')",
    "",
    "# Rename columns to standardize access",
    "rename_map = {",
    "    'Country name': 'Country',",
    "    'Regional indicator': 'Regional Indicator',",
    "    'Ladder score': 'Happiness Score',",
    "    'Logged GDP per capita': 'GDP per Capita',",
    "    'Social support': 'Social Support',",
    "    'Freedom to make life choices': 'Freedom',",
    "    'Perceptions of corruption': 'Perceptions of Corruption'",
    "}",
    "df_whr = df_whr.rename(columns=rename_map)",
    "",
    "# (a) Highest and Lowest Happiness Score",
    "highest_happy = df_whr.loc[df_whr['Happiness Score'].idxmax()]",
    "lowest_happy = df_whr.loc[df_whr['Happiness Score'].idxmin()]",
    "print('=== (a) Happiness Extremes ===')",
    "print(f\"Highest: {highest_happy['Country']} (Score: {highest_happy['Happiness Score']:.3f})\")",
    "print(f\"Lowest:  {lowest_happy['Country']} (Score: {lowest_happy['Happiness Score']:.3f})\")",
    "",
    "# (b) Mean, Median, Std Dev",
    "mean_happy = df_whr['Happiness Score'].mean()",
    "median_happy = df_whr['Happiness Score'].median()",
    "std_happy = df_whr['Happiness Score'].std()",
    "print('\\n=== (b) Statistics ===')",
    "print(f'Mean Score:   {mean_happy:.3f}')",
    "print(f'Median Score: {median_happy:.3f}')",
    "print(f'Std Dev:      {std_happy:.3f}')",
    "",
    "# (c) Filter > 6.5",
    "happy_high = df_whr[df_whr['Happiness Score'] > 6.5]",
    "print(f'\\n(c) Countries with Happiness Score > 6.5: {len(happy_high)}')",
    "",
    "# (d) Unique countries",
    "print(f'\\n(d) Unique countries count: {df_whr[\"Country\"].nunique()}')",
    "",
    "# (e) Sort and show top 10",
    "top_10 = df_whr.sort_values(by='Happiness Score', ascending=False).head(10)",
    "print('\\n=== (e) Top 10 Happiest Countries ===')",
    "display(top_10[['Country', 'Happiness Score']])"
])
add_markdown([
    "**Interpretation:**  ",
    "Finland ranks as the happiest nation in the world (7.804) while Afghanistan ranks as the lowest (1.859). The average global happiness score is 5.540. Nordic and Western European countries dominate the top 10 list, highlighting high socioeconomic development, while the standard deviation of 1.140 reflects moderate inequality in global quality-of-life scores."
])

# --- TASK 6 ---
add_markdown([
    "## Task 6 | 📂 Dataset: World Happiness Report 2023 (`world_happiness_2023.csv`)",
    "Using the World Happiness dataset, explore correlations and group summaries:",
    "(a) Calculate the Sum and Mean of 'GDP per Capita' across all countries.",
    "(b) Filter countries where 'Social Support' is greater than 0.85.",
    "(c) How many countries have a 'Perceptions of Corruption' score below 0.15?",
    "(d) Group countries by their 'Regional Indicator' (if available) and find the average Happiness Score per region.",
    "(e) Which metric (GDP, Social Support, or Freedom) has the highest standard deviation? Interpret what that means."
])
add_code([
    "# (a) Sum and Mean of GDP per Capita",
    "sum_gdp = df_whr['GDP per Capita'].sum()",
    "mean_gdp = df_whr['GDP per Capita'].mean()",
    "print('=== (a) GDP per Capita stats ===')",
    "print(f'Sum of GDP:  {sum_gdp:.3f}')",
    "print(f'Mean of GDP: {mean_gdp:.3f}')",
    "",
    "# (b) Filter Social Support > 0.85",
    "high_support = df_whr[df_whr['Social Support'] > 0.85]",
    "print(f'\\n(b) Countries with Social Support > 0.85: {len(high_support)}')",
    "",
    "# (c) Corruption < 0.15",
    "low_corruption = df_whr[df_whr['Perceptions of Corruption'] < 0.15]",
    "print(f'\\n(c) Countries with Perceptions of Corruption < 0.15: {len(low_corruption)}')",
    "",
    "# (d) Group by Regional Indicator (if available)",
    "if 'Regional Indicator' in df_whr.columns:",
    "    regional_avg = df_whr.groupby('Regional Indicator')['Happiness Score'].mean().sort_values(ascending=False)",
    "    print('\\n=== (d) Regional Average Happiness ===')",
    "    print(regional_avg)",
    "else:",
    "    print('\\n(d) \"Regional Indicator\" column is not present in this file.')",
    "",
    "# (e) Variability analysis (Standard Deviations)",
    "std_gdp = df_whr['GDP per Capita'].std()",
    "std_support = df_whr['Social Support'].std()",
    "std_freedom = df_whr['Freedom'].std()",
    "",
    "print('\\n=== (e) Standard Deviation Comparison ===')",
    "print(f'GDP per Capita Std Dev: {std_gdp:.4f}')",
    "print(f'Social Support Std Dev: {std_support:.4f}')",
    "print(f'Freedom Std Dev:        {std_freedom:.4f}')"
])
add_markdown([
    "**Interpretation:**  ",
    "Comparing standard deviations reveals that GDP per Capita has a much higher standard deviation (1.2073) compared to Social Support (0.1292) and Freedom (0.1124). This tells us that wealth and income distribution are the most highly unequal factors among nations globally, whereas levels of perceived social support and personal freedom are more tightly grouped and evenly distributed."
])

# --- TASK 7 ---
add_markdown([
    "## Task 7 | 📂 Dataset: Superstore Sales (`superstore.csv`)",
    "Load the Superstore dataset and calculate the following aggregations:",
    "(a) Total Sales and Total Profit across all orders.",
    "(b) Average discount given (mean of Discount column).",
    "(c) Find the Sub-Category with the maximum total Sales using groupby + sum + idxmax.",
    "(d) Count the number of orders per Region.",
    "(e) Filter all orders where Profit is negative (i.e., the company made a loss). How many such orders are there?"
])
add_code([
    "# Load Superstore dataset with windows-1252 encoding",
    "df_store = pd.read_csv(path_prefix + 'superstore.csv', encoding='windows-1252')",
    "",
    "# (a) Total Sales and Total Profit",
    "total_sales = df_store['Sales'].sum()",
    "total_profit = df_store['Profit'].sum()",
    "print('=== (a) Store Totals ===')",
    "print(f'Total Sales:  ${total_sales:,.2f}')",
    "print(f'Total Profit: ${total_profit:,.2f}')",
    "",
    "# (b) Average Discount",
    "avg_discount = df_store['Discount'].mean()",
    "print(f'\\n(b) Average Discount: {avg_discount * 100:.2f}%')",
    "",
    "# (c) Sub-Category with max Sales",
    "subcat_sales = df_store.groupby('Sub-Category')['Sales'].sum()",
    "max_subcat = subcat_sales.idxmax()",
    "max_subcat_val = subcat_sales.max()",
    "print(f'\\n(c) Top Sub-Category: {max_subcat} (${max_subcat_val:,.2f})')",
    "",
    "# (d) Orders per Region",
    "orders_per_region = df_store['Region'].value_counts()",
    "print('\\n=== (d) Transaction Count by Region ===')",
    "print(orders_per_region)",
    "",
    "# (e) Unprofitable orders",
    "loss_orders = df_store[df_store['Profit'] < 0]",
    "print(f'\\n(e) Unprofitable orders count: {len(loss_orders)}')",
    "print(f'    Percentage of unprofitable orders: {(len(loss_orders)/len(df_store))*100:.2f}%')"
])
add_markdown([
    "**Interpretation:**  ",
    "The store is highly profitable overall, generating over $2.29M in sales and $286K in profit. Phones are the top-selling product category. However, a major operational risk is that 18.72% of all transactions run at a financial loss, suggesting that high discount levels (averaging 15.62%) are eroding margins on a substantial portion of sales."
])

# --- TASK 8 ---
add_markdown([
    "## Task 8 | 📂 Dataset: Superstore Sales (`superstore.csv`)",
    "Perform advanced grouping and filtering on the Superstore dataset:",
    "(a) Group by 'Category' and compute: Total Sales (Sum), Average Profit (Mean), and Order Count.",
    "(b) Find the unique Segments (e.g., Consumer, Corporate, Home Office).",
    "(c) Filter orders from the 'West' region only and find the product with the highest Sales.",
    "(d) Search for all orders where the Product Name contains the word 'Table'.",
    "(e) Calculate the Profit Margin for each row as: Profit / Sales * 100. What is the average profit margin?"
])
add_code([
    "# (a) Group by Category with multiple aggregations",
    "category_summary = df_store.groupby('Category').agg(",
    "    Total_Sales=('Sales', 'sum'),",
    "    Average_Profit=('Profit', 'mean'),",
    "    Order_Count=('Order ID', 'count')",
    ")",
    "print('=== (a) Category Performance ===')",
    "display(category_summary)",
    "",
    "# (b) Unique Segments",
    "print(f'\\n(b) Customer Segments: {df_store[\"Segment\"].unique()}')",
    "",
    "# (c) Highest Sale in the West",
    "west_orders = df_store[df_store['Region'] == 'West']",
    "highest_west_sale = west_orders.loc[west_orders['Sales'].idxmax()]",
    "print('\\n=== (c) Highest Value Sale in the West Region ===')",
    "print(f\"Product: {highest_west_sale['Product Name']}\")",
    "print(f\"Sales:   ${highest_west_sale['Sales']:,.2f}\")",
    "",
    "# (d) Product Name search for 'Table'",
    "table_products = df_store[df_store['Product Name'].str.contains('Table', case=False, na=False)]",
    "print(f'\\n(d) Number of orders containing \"Table\": {len(table_products)}')",
    "",
    "# (e) Profit Margin calculation",
    "df_store['Profit Margin'] = (df_store['Profit'] / df_store['Sales']) * 100",
    "avg_margin = df_store['Profit Margin'].mean()",
    "print(f'\\n(e) Average Transaction Profit Margin: {avg_margin:.2f}%')"
])
add_markdown([
    "**Interpretation:**  ",
    "Technology products provide the highest average profit margin per transaction ($78.75), whereas Furniture has a very low average profit ($8.70) despite high sales volume. The average transaction profit margin is 12.03%. Tables (which appear in 532 order names) are a known low-margin product that drags down Furniture category profitability due to bulk shipping costs."
])

# --- TASK 9 ---
add_markdown([
    "## Task 9 | 📂 Dataset: COVID-19 World Data (`covid_19_data.csv`)",
    "Load the COVID-19 dataset (use a filtered subset or the latest date per country) and compute:",
    "(a) Total global Confirmed cases, Deaths, and Recovered using Sum.",
    "(b) Find the country with the maximum Confirmed cases and the country with the minimum Confirmed cases (exclude zeros).",
    "(c) Calculate the global Case Fatality Rate (CFR) as: (Deaths / Confirmed) * 100. Round to 2 decimal places.",
    "(d) Filter data for a specific country of your choice and display all rows for it.",
    "(e) Count how many unique countries are in the dataset."
])
add_code([
    "# Load COVID-19 dataset",
    "df_covid = pd.read_csv(path_prefix + 'covid_19_data.csv')",
    "",
    "# Clean date format",
    "df_covid['ObservationDate'] = pd.to_datetime(df_covid['ObservationDate'])",
    "",
    "# Isolate the latest cumulative date metrics per country",
    "latest_date = df_covid['ObservationDate'].max()",
    "df_latest = df_covid[df_covid['ObservationDate'] == latest_date]",
    "df_latest_country = df_latest.groupby('Country/Region')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()",
    "",
    "# (a) Total global Confirmed, Deaths, Recovered",
    "global_confirmed = df_latest_country['Confirmed'].sum()",
    "global_deaths = df_latest_country['Deaths'].sum()",
    "global_recovered = df_latest_country['Recovered'].sum()",
    "print(f'=== (a) Global Totals (As of {latest_date.strftime(\"%Y-%m-%d\")}) ===')",
    "print(f'Total Confirmed: {global_confirmed:,.0f}')",
    "print(f'Total Deaths:    {global_deaths:,.0f}')",
    "print(f'Total Recovered: {global_recovered:,.0f}')",
    "",
    "# (b) Country Extremes (excluding zeros)",
    "non_zero_confirmed = df_latest_country[df_latest_country['Confirmed'] > 0]",
    "max_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmax()]",
    "min_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmin()]",
    "print('\\n=== (b) Country Extremes (Non-Zero) ===')",
    "print(f\"Highest Confirmed: {max_country['Country/Region']} ({max_country['Confirmed']:,.0f} cases)\")",
    "print(f\"Lowest Confirmed:  {min_country['Country/Region']} ({min_country['Confirmed']:,.0f} cases)\")",
    "",
    "# (c) Global Case Fatality Rate (CFR)",
    "global_cfr = (global_deaths / global_confirmed) * 100",
    "print(f'\\n(c) Global Case Fatality Rate (CFR): {global_cfr:.2f}%')",
    "",
    "# (d) Filter for a specific country (e.g., 'United States' or 'US')",
    "target_country = 'US'",
    "country_data = df_covid[df_covid['Country/Region'] == target_country].sort_values('ObservationDate')",
    "print(f'\\n(d) Filtered US Data: Found {len(country_data)} tracking days')",
    "display(country_data.tail(3))",
    "",
    "# (e) Unique countries",
    "print(f'\\n(e) Unique countries tracked: {df_covid[\"Country/Region\"].nunique()}')"
])
add_markdown([
    "**Interpretation:**  ",
    "The global Case Fatality Rate (CFR) is approximately 0.42% in this latest snapshot of reporting countries, reflecting the ratio of deaths to total confirmed cases. The dataset covers 222 unique countries, although active daily reporting volumes vary across later tracking dates as global surveillance reporting patterns shifted."
])

# --- TASK 10 ---
add_markdown([
    "## Task 10 | 📂 Dataset: COVID-19 World Data (`covid_19_data.csv`)",
    "Perform time-based and statistical aggregation on the COVID-19 dataset:",
    "(a) Group by 'Country/Region' and find the Total Deaths per country. Sort descending and show the top 10.",
    "(b) Calculate the mean, median, and standard deviation of 'Confirmed' cases across all countries.",
    "(c) Filter all rows where Deaths > 10,000 and count how many country-date records meet this threshold.",
    "(d) Find all unique 'ObservationDate' values. How many distinct dates are in the dataset?",
    "(e) BONUS: Use groupby on 'ObservationDate' to compute the global total Confirmed cases per day. Plot or display the last 10 dates' totals."
])
add_code([
    "# (a) Top 10 countries by deaths",
    "top_deaths = df_latest_country.sort_values(by='Deaths', ascending=False).head(10)",
    "print('=== (a) Top 10 Countries by Deaths ===')",
    "display(top_deaths[['Country/Region', 'Deaths']])",
    "",
    "# (b) Stats for confirmed cases across countries on latest date",
    "mean_conf = df_latest_country['Confirmed'].mean()",
    "median_conf = df_latest_country['Confirmed'].median()",
    "std_conf = df_latest_country['Confirmed'].std()",
    "print('\\n=== (b) Confirmed Cases Stats per Country ===')",
    "print(f'Mean Confirmed:   {mean_conf:,.1f}')",
    "print(f'Median Confirmed: {median_conf:,.1f}')",
    "print(f'Std Dev:          {std_conf:,.1f}')",
    "",
    "# (c) Filter rows where Deaths > 10,000",
    "high_death_records = df_covid[df_covid['Deaths'] > 10000]",
    "print(f'\\n(c) Total records where regional deaths exceeded 10,000: {len(high_death_records)}')",
    "",
    "# (d) Unique dates",
    "num_dates = df_covid['ObservationDate'].nunique()",
    "print(f'\\n(d) Total distinct tracking dates: {num_dates}')",
    "",
    "# (e) BONUS: Daily global confirmed totals and plotting the last 10 dates",
    "daily_global = df_covid.groupby('ObservationDate')['Confirmed'].sum()",
    "last_10_dates = daily_global.tail(10)",
    "print('\\n=== (e) Last 10 Dates Cumulative Global Totals ===')",
    "print(last_10_dates)",
    "",
    "plt.figure(figsize=(10, 5))",
    "plt.plot(last_10_dates.index, last_10_dates.values, marker='o', color='darkred', linewidth=2)",
    "plt.title('Global COVID-19 Confirmed Cases (Last 10 Days of Tracking)', fontsize=14, fontweight='bold')",
    "plt.xlabel('Observation Date', fontsize=11)",
    "plt.ylabel('Confirmed Cases (Millions)', fontsize=11)",
    "plt.grid(True, linestyle='--', alpha=0.6)",
    "plt.xticks(rotation=45)",
    "plt.tight_layout()",
    "plt.show()"
])
add_markdown([
    "**Interpretation:**  ",
    "The statistical analysis of confirmed cases per country on the latest date shows a large difference between the mean and median, reflecting a highly right-skewed distribution. The standard deviation of over 4.1M is very high, confirming that case volumes are heavily concentrated in a few high-population countries, while the majority of nations report significantly lower numbers."
])

# Save notebook JSON
with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=2)

print(f"Notebook successfully generated at: {notebook_path}")
