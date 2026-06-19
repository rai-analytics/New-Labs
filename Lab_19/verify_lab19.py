import os
import pandas as pd
import numpy as np

datasets_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_19\Datasets"

def path(filename):
    return os.path.join(datasets_dir, filename)

print("=" * 60)
print("VERIFYING LAB 19 SOLUTIONS")
print("=" * 60)

# --- TASK 1 ---
print("\n--- Task 1: Titanic Basics ---")
df_titanic = pd.read_csv(path('titanic.csv'))
print(f"(a) Shape: {df_titanic.shape}")
print(f"(b) Total passengers: {len(df_titanic)}")
print("(c) Survival counts:\n", df_titanic['Survived'].value_counts())
female_class1 = df_titanic[(df_titanic['Sex'] == 'female') & (df_titanic['Pclass'] == 1)]
print(f"(d) Female Class 1 count: {len(female_class1)}")
print(f"(e) Unique Embarked values: {df_titanic['Embarked'].unique()}")

# --- TASK 2 ---
print("\n--- Task 2: Titanic Statistics ---")
print(f"(a) Mean Age: {df_titanic['Age'].mean():.2f}")
print(f"(b) Median Age: {df_titanic['Age'].median():.2f}")
print(f"(c) Mode Age: {df_titanic['Age'].mode()[0]:.2f}")
print(f"(d) Std Dev Age: {df_titanic['Age'].std():.2f}")
print(f"(e) Min Age: {df_titanic['Age'].min():.2f}, Max Age: {df_titanic['Age'].max():.2f}")

# --- TASK 3 ---
print("\n--- Task 3: Netflix Inventory ---")
df_netflix = pd.read_csv(path('netflix_titles.csv'))
print(f"(a) Total titles: {len(df_netflix)}")
countries_split = df_netflix['country'].dropna().str.split(',').explode().str.strip()
print(f"(b) Unique countries: {countries_split.nunique()}")
print(f"(c) Most common rating: {df_netflix['rating'].mode()[0]}")
movies_post_2015 = df_netflix[(df_netflix['type'] == 'Movie') & (df_netflix['release_year'] > 2015)]
print(f"(d) Movies released after 2015: {len(movies_post_2015)}")
print("(e) Top 5 directors:\n", df_netflix['director'].dropna().value_counts().head(5))

# --- TASK 4 ---
print("\n--- Task 4: Netflix Grouping ---")
print("(a) Content type counts:\n", df_netflix.groupby('type').size())
india_content = df_netflix[df_netflix['country'].str.contains('India', case=False, na=False)]
print(f"(b) India content count: {len(india_content)}")
print(f"(c) Year range: {df_netflix['release_year'].min()} to {df_netflix['release_year'].max()}")
docs = df_netflix[df_netflix['listed_in'].str.contains('Documentaries', case=False, na=False)]
print(f"(d) Documentaries count: {len(docs)}")
df_netflix['year_added'] = pd.to_datetime(df_netflix['date_added'].str.strip(), errors='coerce').dt.year
print("(e) Added per year (tail 5):\n", df_netflix['year_added'].value_counts().sort_index().tail(5))

# --- TASK 5 ---
print("\n--- Task 5: Happiness Basics ---")
df_whr = pd.read_csv(path('world_happiness_2023.csv'))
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
print(f"(a) Max Happy Country: {df_whr.loc[df_whr['Happiness Score'].idxmax()]['Country']} ({df_whr['Happiness Score'].max():.3f})")
print(f"    Min Happy Country: {df_whr.loc[df_whr['Happiness Score'].idxmin()]['Country']} ({df_whr['Happiness Score'].min():.3f})")
print(f"(b) Mean Happy Score: {df_whr['Happiness Score'].mean():.3f}")
print(f"    Median Happy Score: {df_whr['Happiness Score'].median():.3f}")
print(f"    Std Dev Happy Score: {df_whr['Happiness Score'].std():.3f}")
print(f"(c) Countries with Happy Score > 6.5: {len(df_whr[df_whr['Happiness Score'] > 6.5])}")
print(f"(d) Unique countries count: {df_whr['Country'].nunique()}")
print("(e) Top 5 countries:\n", df_whr.sort_values(by='Happiness Score', ascending=False)[['Country', 'Happiness Score']].head(5))

# --- TASK 6 ---
print("\n--- Task 6: Happiness Analysis ---")
print(f"(a) Sum GDP per Capita: {df_whr['GDP per Capita'].sum():.3f}")
print(f"    Mean GDP per Capita: {df_whr['GDP per Capita'].mean():.3f}")
print(f"(b) Social Support > 0.85: {len(df_whr[df_whr['Social Support'] > 0.85])}")
print(f"(c) Corruption < 0.15: {len(df_whr[df_whr['Perceptions of Corruption'] < 0.15])}")
if 'Regional Indicator' in df_whr.columns:
    print("(d) Avg Happiness by Region:\n", df_whr.groupby('Regional Indicator')['Happiness Score'].mean())
else:
    print("(d) 'Regional Indicator' column not present in this file.")
print(f"(e) Std Dev GDP: {df_whr['GDP per Capita'].std():.4f}")
print(f"    Std Dev Social Support: {df_whr['Social Support'].std():.4f}")
print(f"    Std Dev Freedom: {df_whr['Freedom'].std():.4f}")

# --- TASK 7 ---
print("\n--- Task 7: Superstore Basics ---")
df_store = pd.read_csv(path('superstore.csv'), encoding='windows-1252')
print(f"(a) Total Sales: ${df_store['Sales'].sum():,.2f}")
print(f"    Total Profit: ${df_store['Profit'].sum():,.2f}")
print(f"(b) Average Discount: {df_store['Discount'].mean()*100:.2f}%")
subcat_sales = df_store.groupby('Sub-Category')['Sales'].sum()
print(f"(c) Top Sub-Category: {subcat_sales.idxmax()} (${subcat_sales.max():,.2f})")
print("(d) Orders per Region:\n", df_store['Region'].value_counts())
loss_orders = df_store[df_store['Profit'] < 0]
print(f"(e) Loss Orders count: {len(loss_orders)}")

# --- TASK 8 ---
print("\n--- Task 8: Superstore Analysis ---")
print("(a) Category Performance:\n", df_store.groupby('Category').agg(
    Total_Sales=('Sales', 'sum'),
    Average_Profit=('Profit', 'mean'),
    Order_Count=('Order ID', 'count')
))
print(f"(b) Customer Segments: {df_store['Segment'].unique()}")
west_orders = df_store[df_store['Region'] == 'West']
highest_sale_west = west_orders.loc[west_orders['Sales'].idxmax()]
print(f"(c) Highest sale West: {highest_sale_west['Product Name']} (${highest_sale_west['Sales']:.2f})")
table_products = df_store[df_store['Product Name'].str.contains('Table', case=False, na=False)]
print(f"(d) Orders with 'Table' in name: {len(table_products)}")
df_store['Profit Margin'] = (df_store['Profit'] / df_store['Sales']) * 100
print(f"(e) Average Transaction Profit Margin: {df_store['Profit Margin'].mean():.2f}%")

# --- TASK 9 ---
print("\n--- Task 9: COVID-19 Basics ---")
df_covid = pd.read_csv(path('covid_19_data.csv'))
df_covid['ObservationDate'] = pd.to_datetime(df_covid['ObservationDate'])
latest_date = df_covid['ObservationDate'].max()
df_latest = df_covid[df_covid['ObservationDate'] == latest_date]
df_latest_country = df_latest.groupby('Country/Region')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()

print(f"Latest Date in file: {latest_date.strftime('%Y-%m-%d')}")
print(f"(a) Global Confirmed: {df_latest_country['Confirmed'].sum():,}")
print(f"    Global Deaths:    {df_latest_country['Deaths'].sum():,}")
print(f"    Global Recovered: {df_latest_country['Recovered'].sum():,}")

non_zero_confirmed = df_latest_country[df_latest_country['Confirmed'] > 0]
max_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmax()]
min_country = non_zero_confirmed.loc[non_zero_confirmed['Confirmed'].idxmin()]
print(f"(b) Highest Confirmed Country: {max_country['Country/Region']} ({max_country['Confirmed']:,})")
print(f"    Lowest Confirmed Country:  {min_country['Country/Region']} ({min_country['Confirmed']:,})")
global_cfr = (df_latest_country['Deaths'].sum() / df_latest_country['Confirmed'].sum()) * 100
print(f"(c) Global Case Fatality Rate: {global_cfr:.2f}%")
country_data = df_covid[df_covid['Country/Region'] == 'United States'] # Fallback standard JHU location name check
if len(country_data) == 0:
    country_data = df_covid[df_covid['Country/Region'] == 'US']
print(f"(d) Records for US: {len(country_data)} days")
print(f"(e) Unique countries count: {df_covid['Country/Region'].nunique()}")

# --- TASK 10 ---
print("\n--- Task 10: COVID-19 Analysis ---")
print("(a) Top 10 countries by deaths:\n", df_latest_country.sort_values(by='Deaths', ascending=False)[['Country/Region', 'Deaths']].head(10))
print(f"(b) Confirmed stats per country:\n  Mean: {df_latest_country['Confirmed'].mean():,.2f}\n  Median: {df_latest_country['Confirmed'].median():,.2f}\n  Std Dev: {df_latest_country['Confirmed'].std():,.2f}")
high_death_records = df_covid[df_covid['Deaths'] > 10000]
print(f"(c) Records with Deaths > 10,000: {len(high_death_records)}")
print(f"(d) Distinct dates count: {df_covid['ObservationDate'].nunique()}")
daily_global = df_covid.groupby('ObservationDate')['Confirmed'].sum()
print("(e) Last 5 dates cumulative global Confirmed cases:\n", daily_global.tail(5))
print("\n" + "=" * 60)
print("VERIFICATION COMPLETED SUCCESSFULLY")
print("=" * 60)
