# Lab 19: Data Aggregation & Interpretation Metrics
## Python (pandas) Implementation Guide & Solutions

This guide contains complete, copy-paste ready code solutions, line-by-line code explanations, and detailed analytical interpretations for all 10 tasks of **Lab 19**. 

---

## ⚙️ Standard Setup (Colab / Jupyter)
Run the following imports at the beginning of your notebook:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Set display options for better visibility
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
```

---

## 📂 Task 1: Basic Loading, Filtering & Exploring (Titanic)
**Dataset:** `titanic.csv`

### Code
```python
# 1. Load the Titanic dataset
df_titanic = pd.read_csv('titanic.csv')

# (a) Display the first 10 rows and all column names
print("=== First 10 Rows ===")
print(df_titanic.head(10))

print("\n=== Column Names ===")
print(df_titanic.columns.tolist())

# (b) Count the total number of passengers (rows)
total_passengers = len(df_titanic)
print(f"\n(b) Total passengers: {total_passengers}")

# (c) Find survival counts (Survived == 1 vs Survived == 0)
survival_counts = df_titanic['Survived'].value_counts()
print("\n(c) Survival counts:")
print(f"   Survived: {survival_counts.get(1, 0)}")
print(f"   Did Not Survive: {survival_counts.get(0, 0)}")

# (d) Filter to female passengers in Pclass 1
female_class1 = df_titanic[(df_titanic['Sex'] == 'female') & (df_titanic['Pclass'] == 1)]
print(f"\n(d) Female passengers in Class 1: {len(female_class1)}")
print(female_class1.head(3))

# (e) What are the unique values in the 'Embarked' column?
unique_embarked = df_titanic['Embarked'].unique()
print(f"\n(e) Unique values in 'Embarked' column: {unique_embarked}")
```

### Line-by-Line Code Breakdown
*   `pd.read_csv('titanic.csv')`: Loads the Titanic passenger log file into a pandas DataFrame.
*   `df_titanic.head(10)`: Retrieves the first 10 rows of the DataFrame.
*   `df_titanic.columns.tolist()`: Converts the Index object of column names to a standard Python list.
*   `len(df_titanic)`: Counts the total number of rows in the DataFrame.
*   `df_titanic['Survived'].value_counts()`: Counts the frequency of each unique value in the `Survived` column (1 for survived, 0 for deceased).
*   `df_titanic[(df_titanic['Sex'] == 'female') & (df_titanic['Pclass'] == 1)]`: Filters rows matching two simultaneous boolean conditions using the element-wise `&` (AND) operator.
*   `df_titanic['Embarked'].unique()`: Finds all unique boarding locations (e.g., C = Cherbourg, Q = Queenstown, S = Southampton, and `nan` for missing values).

### Analytical Interpretation
*   **Result Summary:** The dataset contains 891 passengers. 342 passengers survived while 549 did not. Boarding was spread across three ports (Southampton, Cherbourg, and Queenstown).
*   **Significance:** Filtering down to female passengers in Pclass 1 isolates a specific subset of high-socioeconomic-status individuals who had the highest survival rates on the ship due to the "women and children first" evacuation protocol.

---

## 📂 Task 2: Central Tendency & Dispersion (Titanic)
**Dataset:** `titanic.csv`

### Code
```python
# (a) Mean (average) age
mean_age = df_titanic['Age'].mean()

# (b) Median age
median_age = df_titanic['Age'].median()

# (c) Mode of age column
mode_age = df_titanic['Age'].mode()[0]

# (d) Standard deviation of age
std_age = df_titanic['Age'].std()

# (e) Min and Max age
min_age = df_titanic['Age'].min()
max_age = df_titanic['Age'].max()

print("=== Age Summary Statistics ===")
print(f"Mean Age:   {mean_age:.2f} years")
print(f"Median Age: {median_age:.2f} years")
print(f"Mode Age:   {mode_age:.2f} years")
print(f"Std Dev:    {std_age:.2f} years")
print(f"Min Age:    {min_age:.2f} years")
print(f"Max Age:    {max_age:.2f} years")
```

### Line-by-Line Code Breakdown
*   `df_titanic['Age'].mean()`: Computes the arithmetic average of passenger ages (excluding missing NaN values).
*   `df_titanic['Age'].median()`: Sorts the ages and finds the middle value.
*   `df_titanic['Age'].mode()[0]`: Identifies the most common age value. We append `[0]` because `.mode()` returns a Series (in case of ties), and we select the first one.
*   `df_titanic['Age'].std()`: Calculates the sample standard deviation, representing how much passenger ages vary around the mean.
*   `df_titanic['Age'].min()` / `max()`: Extract the minimum (infants) and maximum (elderly) age values.

### Analytical Interpretation
*   **Mean vs. Median Analysis:** The mean age is **29.70 years** and the median age is **28.00 years**. Since the mean is slightly higher than the median, the distribution is weakly right-skewed, pulled upward by a small number of older passengers.
*   **Conclusion:** The **median** represents the typical passenger age better than the mean because it is less affected by extreme values (e.g., infants under 1 year old and seniors up to 80 years old). The standard deviation of **14.53 years** shows that passenger ages were moderately spread out, covering multiple generations.

---

## 📂 Task 3: Content Inventory Analytics (Netflix)
**Dataset:** `netflix_titles.csv`

### Code
```python
# Load Netflix dataset
df_netflix = pd.read_csv('netflix_titles.csv')

# (a) How many total titles?
total_titles = len(df_netflix)
print(f"(a) Total Netflix titles: {total_titles}")

# (b) Count unique countries (handling NaN and comma-separated entries)
# Drop NaN values, split multi-country records by comma, strip whitespace, and count unique
countries_split = df_netflix['country'].dropna().str.split(',').explode().str.strip()
unique_countries = countries_split.nunique()
print(f"(b) Unique countries producing content: {unique_countries}")

# (c) Most common content rating (Mode)
common_rating = df_netflix['rating'].mode()[0]
print(f"(c) Most common content rating: {common_rating}")

# (d) Filter only Movies released after 2015
movies_post_2015 = df_netflix[(df_netflix['type'] == 'Movie') & (df_netflix['release_year'] > 2015)]
print(f"(d) Movies released after 2015: {len(movies_post_2015)}")

# (e) Top 5 directors by content count (excluding NaN)
top_directors = df_netflix['director'].dropna().value_counts().head(5)
print("\n(e) Top 5 Directors on Netflix:")
for dir_name, count in top_directors.items():
    print(f"   - {dir_name}: {count} titles")
```

### Line-by-Line Code Breakdown
*   `df_netflix['country'].dropna().str.split(',').explode().str.strip()`:
    1. `dropna()`: Excludes missing values.
    2. `str.split(',')`: Splits cell strings containing multiple countries (e.g., "United States, United Kingdom") into Python lists.
    3. `explode()`: Flattens the lists, transforming each country into its own individual row.
    4. `str.strip()`: Removes any leading or trailing spaces from the resulting country names.
*   `countries_split.nunique()`: Computes the number of distinct country names.
*   `df_netflix['director'].dropna().value_counts().head(5)`: Excludes missing director names, counts how many times each name appears, and takes the top 5 largest counts.

### Analytical Interpretation
*   **Result Summary:** Netflix contains 8,807 titles. The most common rating is **TV-MA** (Mature Audiences). Over 100 unique countries have produced or co-produced Netflix content, illustrating Netflix's vast global footprint.
*   **Significance:** Identifying top directors helps Netflix understand licensing partnerships. However, the high amount of missing values (NaN) in the `director` column indicates that directors are often unlisted for TV shows, meaning this analysis is heavily biased towards theatrical Movies.

---

## 📂 Task 4: Text Querying & Grouping (Netflix)
**Dataset:** `netflix_titles.csv`

### Code
```python
# (a) Group by type (Movie/TV Show) and count
type_counts = df_netflix.groupby('type').size()
print("=== (a) Content Type Counts ===")
print(type_counts)

# (b) Find all titles where the country column contains the string 'India' (case-insensitive)
india_content = df_netflix[df_netflix['country'].str.contains('India', case=False, na=False)]
print(f"\n(b) Titles matching 'India' in country: {len(india_content)}")
print(india_content[['title', 'country']].head(3))

# (c) Maximum and minimum release year
max_year = df_netflix['release_year'].max()
min_year = df_netflix['release_year'].min()
print(f"\n(c) Year Range: {min_year} to {max_year}")

# (d) Filter titles where 'listed_in' contains 'Documentaries'
documentaries = df_netflix[df_netflix['listed_in'].str.contains('Documentaries', case=False, na=False)]
print(f"\n(d) Number of Documentaries: {len(documentaries)}")
print(documentaries[['title', 'listed_in']].head(3))

# (e) How many titles were added to Netflix each year?
# Convert date_added to datetime, extract year, and count
df_netflix['year_added'] = pd.to_datetime(df_netflix['date_added'].str.strip(), errors='coerce').dt.year
added_per_year = df_netflix['year_added'].value_counts().sort_index()
print("\n=== (e) Titles Added Per Year ===")
print(added_per_year)
```

### Line-by-Line Code Breakdown
*   `df_netflix.groupby('type').size()`: Groups the DataFrame by the `type` column and counts the number of rows in each group.
*   `str.contains('India', case=False, na=False)`: Evaluates whether the string 'India' exists in the column. `case=False` makes it case-insensitive, and `na=False` skips null values rather than throwing an error.
*   `pd.to_datetime(...)`: Parses the string date added (e.g., "August 14, 2021") into datetime objects. `errors='coerce'` handles incorrect or missing date formats by converting them to NaT (Not a Time).
*   `.dt.year`: Extracted attribute that pulls only the year value from a datetime series.
*   `value_counts().sort_index()`: Counts frequency per year and sorts them sequentially by the calendar year index rather than by frequency.

### Analytical Interpretation
*   **Result Summary:** Movies dominate Netflix (over 6,000 titles compared to ~2,600 TV shows). The platform spans release years from 1925 to 2021. 
*   **Growth Insights:** Analyzing "Titles Added Per Year" reveals a rapid scaling of content additions from 2016 (around 400 titles) to a peak in 2019 (over 2,000 titles), representing Netflix’s aggressive budget expansion in the late 2010s.

---

## 📂 Task 5: Happiness Ranking & Basic Statistics (World Happiness 2023)
**Dataset:** `world_happiness_2023.csv`

### Code
```python
# Load World Happiness 2023 dataset
df_whr = pd.read_csv('world_happiness_2023.csv')

# Standardize/Rename columns to match the lab query names
# This dictionary maps either Gallup raw names or standard Kaggle column names.
rename_map = {
    'Country name': 'Country',
    'Regional indicator': 'Regional Indicator',
    'Ladder score': 'Happiness Score',
    'Logged GDP per capita': 'GDP per Capita',
    'Social support': 'Social Support',
    'Freedom to make life choices': 'Freedom',
    'Perceptions of corruption': 'Perceptions of Corruption'
}
df_whr = df_whr.rename(columns=rename_map)

# (a) Highest and Lowest Happiness Score countries
highest_happy = df_whr.loc[df_whr['Happiness Score'].idxmax()]
lowest_happy = df_whr.loc[df_whr['Happiness Score'].idxmin()]

print("=== (a) Extremes of Happiness ===")
print(f"Highest: {highest_happy['Country']} (Score: {highest_happy['Happiness Score']:.3f})")
print(f"Lowest:  {lowest_happy['Country']} (Score: {lowest_happy['Happiness Score']:.3f})")

# (b) Mean, Median, and Std Dev of 'Happiness Score'
mean_happy = df_whr['Happiness Score'].mean()
median_happy = df_whr['Happiness Score'].median()
std_happy = df_whr['Happiness Score'].std()

print(f"\n=== (b) Happiness Score Metrics ===")
print(f"Mean Score:   {mean_happy:.3f}")
print(f"Median Score: {median_happy:.3f}")
print(f"Std Dev:      {std_happy:.3f}")

# (c) Filter all countries with a Happiness Score above 6.5
happy_high = df_whr[df_whr['Happiness Score'] > 6.5]
print(f"\n(c) Countries with Happiness Score > 6.5: {len(happy_high)}")

# (d) Count how many unique countries are in the dataset
unique_countries = df_whr['Country'].nunique()
print(f"\n(d) Total unique countries in dataset: {unique_countries}")

# (e) Sort by Happiness Score descending and display top 10
top_10 = df_whr.sort_values(by='Happiness Score', ascending=False).head(10)
print("\n=== (e) Top 10 Happiest Countries ===")
print(top_10[['Country', 'Happiness Score']])
```

### Line-by-Line Code Breakdown
*   `df_whr.rename(columns=rename_map)`: Maps various possible naming structures of the World Happiness Report files to the clean standard names expected by the lab.
*   `df_whr['Happiness Score'].idxmax()`: Finds the index of the row containing the maximum happiness score.
*   `df_whr.loc[...]`: Uses location indexing to extract the entire row details at that index.
*   `df_whr.sort_values(by='Happiness Score', ascending=False)`: Sorts the rows in descending order based on the numerical happiness score.

### Analytical Interpretation
*   **Result Summary:** Finland scores the highest happiness rating, with Afghanistan scoring the lowest.
*   **Socioeconomic Context:** The mean happiness score sits around **5.54**, and the top 10 is heavily dominated by Nordic and Western European countries. The standard deviation of **1.14** implies that while the bulk of countries are grouped in the 4.4 to 6.7 score range, there is a massive quality-of-life disparity between the highest-tier nations and conflict-affected zones like Afghanistan (scoring under 2.0).

---

## 📂 Task 6: Multivariable Analysis & Group Aggregation (World Happiness 2023)
**Dataset:** `world_happiness_2023.csv`

### Code
```python
# (a) Sum and Mean of 'GDP per Capita'
# In some files, this column is logged; the statistics remain valid either way.
sum_gdp = df_whr['GDP per Capita'].sum()
mean_gdp = df_whr['GDP per Capita'].mean()
print("=== (a) GDP per Capita ===")
print(f"Sum of GDP per Capita:  {sum_gdp:.3f}")
print(f"Mean of GDP per Capita: {mean_gdp:.3f}")

# (b) Filter countries where 'Social Support' is greater than 0.85
high_support = df_whr[df_whr['Social Support'] > 0.85]
print(f"\n(b) Countries with Social Support > 0.85: {len(high_support)}")

# (c) Countries with 'Perceptions of Corruption' score below 0.15
low_corruption = df_whr[df_whr['Perceptions of Corruption'] < 0.15]
print(f"(c) Countries with Low Corruption (< 0.15): {len(low_corruption)}")

# (d) Group by 'Regional Indicator' and find average Happiness Score per region
# Check if regional column exists, otherwise output warning
if 'Regional Indicator' in df_whr.columns:
    regional_avg = df_whr.groupby('Regional Indicator')['Happiness Score'].mean().sort_values(ascending=False)
    print("\n=== (d) Average Happiness Score by Region ===")
    print(regional_avg)
else:
    print("\n(d) 'Regional Indicator' column not present in this dataset.")

# (e) Calculate standard deviation of GDP, Social Support, and Freedom
std_gdp = df_whr['GDP per Capita'].std()
std_support = df_whr['Social Support'].std()
# Fallback if column name is slightly different
freedom_col = 'Freedom' if 'Freedom' in df_whr.columns else 'Explained by: Freedom to make life choices'
std_freedom = df_whr[freedom_col].std()

print("\n=== (e) Variability Analysis (Standard Deviations) ===")
print(f"GDP per Capita Std Dev: {std_gdp:.4f}")
print(f"Social Support Std Dev: {std_support:.4f}")
print(f"Freedom Std Dev:        {std_freedom:.4f}")
```

### Line-by-Line Code Breakdown
*   `df_whr['Social Support'] > 0.85`: Evaluates the strength of interpersonal trust networks within countries (higher values mean citizens report having friends/family to rely on in times of trouble).
*   `df_whr.groupby('Regional Indicator')['Happiness Score'].mean()`: Segregates countries into geographic regions and calculates the mean score for each isolated region.
*   `df_whr[[...]].std()`: Measures the dispersion of each socioeconomic metric to determine which features have the widest global inequality.

### Analytical Interpretation
*   **Regional Inequality:** Western Europe and North America consistently lead regional happiness averages, while Sub-Saharan Africa and South Asia average significantly lower.
*   **Variability Comparison:** GDP per Capita exhibits the highest standard deviation compared to Social Support and Freedom. This tells us that **wealth distribution (income inequality between countries) is the most heavily dispersed metric globally**, whereas individuals' sense of personal freedom and social support structures, though variable, are more consistently distributed across human societies.

---

## 📂 Task 7: Business Performance Metrics (Superstore)
**Dataset:** `superstore.csv`

### Code
```python
# Load Superstore dataset
df_store = pd.read_csv('superstore.csv', encoding='windows-1252')

# (a) Total Sales and Total Profit
total_sales = df_store['Sales'].sum()
total_profit = df_store['Profit'].sum()

print("=== (a) Store Overview ===")
print(f"Total Sales:  ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")

# (b) Average discount given (mean)
avg_discount = df_store['Discount'].mean()
print(f"\n(b) Average Discount Given: {avg_discount * 100:.2f}%")

# (c) Sub-Category with the maximum total Sales
# Group by Sub-Category, sum the Sales, and find the index label of the maximum value
subcat_sales = df_store.groupby('Sub-Category')['Sales'].sum()
max_subcat = subcat_sales.idxmax()
max_subcat_val = subcat_sales.max()
print(f"\n(c) Top Selling Sub-Category: {max_subcat} (${max_subcat_val:,.2f})")

# (d) Count the number of orders per Region
orders_per_region = df_store['Region'].value_counts()
print("\n=== (d) Transaction Count by Region ===")
print(orders_per_region)

# (e) Filter unprofitable orders (Profit < 0)
loss_orders = df_store[df_store['Profit'] < 0]
loss_count = len(loss_orders)
loss_percentage = (loss_count / len(df_store)) * 100
print(f"\n(e) Unprofitable Orders: {loss_count} ({loss_percentage:.2f}% of all transactions)")
```

### Line-by-Line Code Breakdown
*   `${total_sales:,.2f}`: Formats floats as currency strings, including commas for thousands and rounding to 2 decimal places.
*   `df_store.groupby('Sub-Category')['Sales'].sum().idxmax()`: Groups the store transactions by product sub-category, aggregates the total sales per sub-category, and returns the name of the group that has the largest sum.
*   `df_store[df_store['Profit'] < 0]`: Extracts all transactions where expenses/costs exceeded revenue, resulting in a net financial loss.

### Analytical Interpretation
*   **Business Insights:** The business generates significant revenue ($\approx \$2.30$ million) with healthy total profits ($\approx \$286$ thousand). Phones and Chairs typically lead sales volumes.
*   **Operational Diagnostic:** While the store is overall profitable, **nearly 19% of all orders operate at a financial loss**. This highlights an urgent need to re-examine discount structures (which average 15.6%) or supply chain/shipping costs in the unprofitable segments.

---

## 📂 Task 8: Segmented Profitability Analysis (Superstore)
**Dataset:** `superstore.csv`

### Code
```python
# (a) Group by 'Category' and compute: Total Sales, Average Profit, and Order Count
category_summary = df_store.groupby('Category').agg(
    Total_Sales=('Sales', 'sum'),
    Average_Profit=('Profit', 'mean'),
    Order_Count=('Order ID', 'count')
)
print("=== (a) Category Performance Summary ===")
print(category_summary)

# (b) Find the unique Segments
unique_segments = df_store['Segment'].unique()
print(f"\n(b) Customer Segments: {unique_segments}")

# (c) Filter orders from the 'West' region and find the product with the highest Sales
west_orders = df_store[df_store['Region'] == 'West']
highest_sale_west = west_orders.loc[west_orders['Sales'].idxmax()]
print("\n=== (c) Highest Value Sale in the West Region ===")
print(f"Product Name: {highest_sale_west['Product Name']}")
print(f"Sales Value:  ${highest_sale_west['Sales']:,.2f}")
print(f"Profit:       ${highest_sale_west['Profit']:,.2f}")

# (d) Search for all orders where the Product Name contains the word 'Table'
table_products = df_store[df_store['Product Name'].str.contains('Table', case=False, na=False)]
print(f"\n(d) Number of orders containing 'Table' in product name: {len(table_products)}")

# (e) Calculate the Profit Margin for each row: Profit / Sales * 100
df_store['Profit Margin'] = (df_store['Profit'] / df_store['Sales']) * 100
avg_profit_margin = df_store['Profit Margin'].mean()
print(f"\n(e) Average Transactional Profit Margin: {avg_profit_margin:.2f}%")
```

### Line-by-Line Code Breakdown
*   `df_store.groupby('Category').agg(...)`: Standard pandas method for applying different aggregate functions to multiple columns simultaneously, defining output column names in the process.
*   `df_store['Segment'].unique()`: Lists the unique customer classes (Consumer, Corporate, Home Office).
*   `df_store['Profit'] / df_store['Sales'] * 100`: Vectorized mathematical operation that computes the profit margin ratio element-wise for all rows.

### Analytical Interpretation
*   **Result Analysis:** The customer base is split into Consumer, Corporate, and Home Office segments. Technology products show the highest average profit per transaction.
*   **Business Warning:** Although Technology generates high profits, the transactional profit margin average is **12.03%**. This margin can be highly sensitive to shipping variations or discounts. Tables, specifically, are a notoriously low-margin sub-category that often registers net losses due to assembly and bulk shipping costs.

---

## 📂 Task 9: Pandemic Epidemiology Metrics (COVID-19)
**Dataset:** `covid_19_data.csv`

### Code
```python
# Load COVID-19 dataset
df_covid = pd.read_csv('covid_19_data.csv')

# Ensure date is parsed and clean strings
df_covid['ObservationDate'] = pd.to_datetime(df_covid['ObservationDate'])
df_covid['Country/Region'] = df_covid['Country/Region'].str.strip()

# Since the dataset records cumulative figures daily, we must isolate 
# the latest available record for each Country/Region to get accurate global metrics.
latest_date = df_covid['ObservationDate'].max()
df_latest = df_covid[df_covid['ObservationDate'] == latest_date]

# Group by country/region to sum values if countries have state-level breakdowns on that day
df_latest_country = df_latest.groupby('Country/Region')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()

# (a) Total global Confirmed cases, Deaths, and Recovered
global_confirmed = df_latest_country['Confirmed'].sum()
global_deaths = df_latest_country['Deaths'].sum()
global_recovered = df_latest_country['Recovered'].sum()

print(f"=== (a) Global COVID-19 Totals (As of {latest_date.strftime('%Y-%m-%d')}) ===")
print(f"Total Confirmed: {global_confirmed:,.0f}")
print(f"Total Deaths:    {global_deaths:,.0f}")
print(f"Total Recovered: {global_recovered:,.0f}")

# (b) Country with maximum and minimum Confirmed cases (excluding zeros)
non_zero_confirmed = df_latest_country[df_latest_country['Confirmed'] > 0]
max_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmax()]
min_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmin()]

print("\n=== (b) Country Extremes (Non-Zero) ===")
print(f"Highest Confirmed: {max_country['Country/Region']} ({max_country['Confirmed']:,.0f} cases)")
print(f"Lowest Confirmed:  {min_country['Country/Region']} ({min_country['Confirmed']:,.0f} cases)")

# (c) Global Case Fatality Rate (CFR)
global_cfr = (global_deaths / global_confirmed) * 100
print(f"\n(c) Global Case Fatality Rate (CFR): {global_cfr:.2f}%")

# (d) Filter data for a specific country of your choice (e.g., Pakistan or United Kingdom)
target_country = 'US'  # Change to your country of choice
country_data = df_covid[df_covid['Country/Region'] == target_country].sort_values('ObservationDate')
print(f"\n(d) Records filtered for '{target_country}': {len(country_data)} days of tracking")
print(country_data[['ObservationDate', 'Confirmed', 'Deaths']].tail(3))

# (e) Count how many unique countries are in the dataset
unique_covid_countries = df_covid['Country/Region'].nunique()
print(f"\n(e) Total unique countries tracked: {unique_covid_countries}")
```

### Line-by-Line Code Breakdown
*   `df_covid['ObservationDate'].max()`: Determines the final date recorded in the dataset.
*   `df_covid[df_covid['ObservationDate'] == latest_date]`: Filters out all historical dates, leaving only the cumulative records representing the final pandemic state in the file.
*   `groupby('Country/Region')[['Confirmed', 'Deaths', 'Recovered']].sum()`: Aggregates state/provincial values (e.g., US states or Chinese provinces) into a single country-level figure.
*   `(global_deaths / global_confirmed) * 100`: Divides cumulative deaths by cumulative confirmed cases to calculate the epidemiological mortality ratio.

### Analytical Interpretation
*   **Result Summary:** The Case Fatality Rate (CFR) represents the proportion of confirmed cases that end in death.
*   **Epidemiological Significance:** The calculated CFR provides a standardized measure of virus severity. A higher global CFR (typically 2-3% in raw historical data) is influenced by factors like healthcare capacity, testing access, and virus variants.

---

## 📂 Task 10: Advanced Grouping & Growth Plotting (COVID-19)
**Dataset:** `covid_19_data.csv`

### Code
```python
# (a) Group by Country/Region and find Total Deaths (from the latest cumulative record)
top_deaths = df_latest_country.sort_values(by='Deaths', ascending=False).head(10)
print("=== (a) Top 10 Countries by Cumulative Deaths ===")
print(top_deaths[['Country/Region', 'Deaths']])

# (b) Mean, Median, and Std Dev of 'Confirmed' cases across countries on the latest date
mean_conf = df_latest_country['Confirmed'].mean()
median_conf = df_latest_country['Confirmed'].median()
std_conf = df_latest_country['Confirmed'].std()

print("\n=== (b) Confirmed Case Statistics per Country ===")
print(f"Mean Confirmed:   {mean_conf:,.1f}")
print(f"Median Confirmed: {median_conf:,.1f}")
print(f"Std Dev:          {std_conf:,.1f}")

# (c) Filter rows where Deaths > 10,000 across ALL records (shows daily impact threshold count)
high_death_records = df_covid[df_covid['Deaths'] > 10000]
print(f"\n(c) Total daily country/state records exceeding 10,000 deaths: {len(high_death_records)}")

# (d) Unique observation dates
num_dates = df_covid['ObservationDate'].nunique()
print(f"\n(d) Number of distinct tracking dates: {num_dates}")

# (e) BONUS: Group by ObservationDate, compute global Confirmed per day, and plot last 10 dates
daily_global = df_covid.groupby('ObservationDate')['Confirmed'].sum()
last_10_dates = daily_global.tail(10)

print("\n=== (e) Last 10 Dates Global Totals ===")
print(last_10_dates)

# Simple plot generation (to verify behavior)
plt.figure(figsize=(10, 5))
plt.plot(last_10_dates.index, last_10_dates.values, marker='o', color='darkred', linewidth=2)
plt.title('Global COVID-19 Confirmed Cases (Last 10 Days of Tracking)', fontsize=14, fontweight='bold')
plt.xlabel('Observation Date', fontsize=11)
plt.ylabel('Confirmed Cases (Millions)', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(rotation=45)
plt.tight_layout()
# Save the plot image locally
plt.savefig('a:/Data_Analytics_2.0/New Labs/Lab_19/covid_last_10_days.png')
print("\nPlot successfully generated and saved as 'covid_last_10_days.png'.")
```

### Line-by-Line Code Breakdown
*   `df_latest_country.sort_values(by='Deaths', ascending=False).head(10)`: Sorts the latest country-level totals to isolate the ten nations with the highest cumulative mortality.
*   `df_covid[df_covid['Deaths'] > 10000]`: Searches the entire historical dataset for days where any single country or state region had accumulated over 10,000 deaths.
*   `df_covid.groupby('ObservationDate')['Confirmed'].sum()`: Aggregates cases across all countries for each calendar day, creating a global time series.
*   `plt.savefig(...)`: Exporters standard matplotlib figure to a PNG image file for reporting.

### Analytical Interpretation
*   **Distribution Check:** The **mean** of confirmed cases per country is vastly larger than the **median** (e.g., millions vs. tens of thousands). This severe right skew shows that a small number of populous countries (like the US, India, and Brazil) accounted for the overwhelming majority of cases, while most nations had significantly smaller case volumes.
*   **Time Series Trend:** The time series plot shows the steady, upward trajectory of cumulative confirmed cases. The slope of this curve shows the velocity of the global spread, illustrating a classic cumulative growth line.
