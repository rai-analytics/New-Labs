
DATA ANALYTICS PROGRAMME

LAB 7
Data Manipulation: Import, Store & Export
─────────────────────────────────────────────────────
ETL Processes  •  Python / Pandas  •  Microsoft Excel  •  Power Query  •  CSV Format



  1.  Introduction & Learning Objectives

This lab develops your practical skills in ETL (Extract, Transform, Load) — the backbone of every data analytics pipeline. You will work exclusively with CSV files, the most universal data exchange format in industry, across ten unique real-world Kaggle datasets covering diverse domains.

Learning Objectives

ETL Process Overview

Dataset Overview — All 10 Tasks

  2.  Tasks 1 – 5   ✔ SOLVED

  Task 1  Extract & Inspect a CSV — Netflix Shows Dataset   ✔ SOLVED  


Objective
Load the Netflix CSV file and perform a thorough initial inspection — shape, column names, data types, missing values, and unique value counts. This is the EXTRACT phase of ETL.

Full Solution
# ── Task 1: Extract & Inspect — Netflix Shows CSV ──────────────
import pandas as pd
import numpy as np
 
# EXTRACT: load CSV
# encoding='utf-8' handles special characters in titles/cast names
df = pd.read_csv('netflix_titles.csv',
                  encoding='utf-8',
                  parse_dates=['date_added'])
 
# ── Step 1: Shape ───────────────────────────────────────────────
print(f'Rows   : {df.shape[0]}')
print(f'Columns: {df.shape[1]}')
print(f'Column names: {list(df.columns)}')
 
# ── Step 2: Data types ──────────────────────────────────────────
print('\nData types:')
print(df.dtypes)
 
# ── Step 3: Missing values ──────────────────────────────────────
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_report = pd.DataFrame({
    'Missing Count': missing,
    'Missing %':     missing_pct
}).query('`Missing Count` > 0').sort_values('Missing %', ascending=False)
print('\nMissing Values:')
print(missing_report)
 
# ── Step 4: Unique values per column ────────────────────────────
print('\nUnique values per column:')
for col in df.columns:
    print(f'  {col}: {df[col].nunique()} unique')
 
# ── Step 5: Preview ─────────────────────────────────────────────
print('\nFirst 5 rows:')
print(df.head())


Key Concepts

  Task 2  Transform — Clean & Standardise World Happiness Data   ✔ SOLVED  


Objective
Clean the World Happiness CSV: rename verbose columns, handle missing values, remove duplicates, cast types, and add a derived Happiness_Tier column. This is the TRANSFORM phase.

Full Solution
# ── Task 2: Transform — World Happiness Report CSV ─────────────
df_happy = pd.read_csv('world_happiness_2024.csv', encoding='utf-8')
 
# Step 1 — Rename long column names for usability
df_happy.rename(columns={
    'Country name':                'country',
    'Ladder score':                'happiness_score',
    'Log GDP per capita':          'log_gdp',
    'Social support':              'social_support',
    'Healthy life expectancy':     'life_expectancy',
    'Freedom to make life choices':'freedom',
    'Perceptions of corruption':   'corruption',
    'upperwhisker':                'score_upper',
    'lowerwhisker':                'score_lower'
}, inplace=True)
 
# Step 2 — Remove exact duplicate rows
before = len(df_happy)
df_happy.drop_duplicates(inplace=True)
print(f'Duplicates removed: {before - len(df_happy)}')
 
# Step 3 — Standardise country names: strip + title case
df_happy['country'] = df_happy['country'].str.strip().str.title()
 
# Step 4 — Fill missing numeric columns with column median
num_cols = ['log_gdp','social_support','life_expectancy',
            'freedom','corruption','Generosity']
for col in num_cols:
    df_happy[col] = df_happy[col].fillna(df_happy[col].median())
 
# Step 5 — Round all score columns to 3 decimal places
df_happy[num_cols + ['happiness_score']] = \
    df_happy[num_cols + ['happiness_score']].round(3)
 
# Step 6 — Derived column: Happiness_Tier
conditions = [
    df_happy['happiness_score'] >= 7.0,
    df_happy['happiness_score'].between(5.0, 6.999),
    df_happy['happiness_score'] < 5.0
]
tiers = ['High', 'Medium', 'Low']
df_happy['happiness_tier'] = np.select(conditions, tiers, default='Unknown')
 
# Step 7 — LOAD back to CSV
df_happy.to_csv('happiness_clean.csv', index=False, encoding='utf-8')
print(df_happy[['country','happiness_score','happiness_tier']].head(10))


Key Concepts

  Task 3  Aggregate & Group — Air Quality Index by City & Year   ✔ SOLVED  


Objective
Use Pandas groupby and aggregation to analyse air quality trends by city and year. Identify the most and least polluted cities, compute monthly AQI averages, and export a summary CSV.

Full Solution
# ── Task 3: Aggregate — Air Quality Index CSV ───────────────────
df_aqi = pd.read_csv('city_day.csv',
                      encoding='utf-8',
                      parse_dates=['date'])
 
# Step 1 — Drop rows where AQI is missing (cannot aggregate without it)
df_aqi.dropna(subset=['AQI'], inplace=True)
print(f'Rows after AQI null drop: {len(df_aqi)}')
 
# Step 2 — Extract year and month from date column
df_aqi['year']  = df_aqi['date'].dt.year
df_aqi['month'] = df_aqi['date'].dt.month
 
# Step 3 — City-level summary: mean, max, min AQI
city_summary = (df_aqi
    .groupby('City')
    .agg(
        avg_aqi  = ('AQI', 'mean'),
        max_aqi  = ('AQI', 'max'),
        min_aqi  = ('AQI', 'min'),
        days_data= ('AQI', 'count')
    )
    .round(1)
    .sort_values('avg_aqi', ascending=False)
    .reset_index()
)
print('\nTop 5 Most Polluted Cities (avg AQI):')
print(city_summary.head())
 
# Step 4 — Monthly trend across all cities
monthly_aqi = (df_aqi
    .groupby(['year', 'month'])['AQI']
    .mean()
    .round(1)
    .reset_index()
    .rename(columns={'AQI': 'avg_monthly_aqi'})
)
print('\nMonthly AQI trend (sample):')
print(monthly_aqi.head(12))
 
# Step 5 — AQI bucket frequency
bucket_counts = df_aqi['AQI_Bucket'].value_counts().reset_index()
bucket_counts.columns = ['AQI_Bucket', 'count']
print('\nAQI Bucket Distribution:')
print(bucket_counts)
 
# Step 6 — LOAD: export two summary CSVs
city_summary.to_csv('aqi_city_summary.csv',   index=False)
monthly_aqi.to_csv('aqi_monthly_trend.csv',   index=False)
print('\nSummary CSVs saved.')


Key Concepts

  Task 4  Filter, Sort & Export — E-Commerce Sales Analysis   ✔ SOLVED  


Objective
Apply multi-condition filtering, sorting, column selection, and computed column creation on the e-commerce dataset. Export three targeted CSV slices for different business stakeholders.

Full Solution
# ── Task 4: Filter, Sort & Export — E-Commerce Sales CSV ────────
df_sales = pd.read_csv('Amazon Sale Report.csv',
                        encoding='utf-8',
                        parse_dates=['Date'],
                        low_memory=False)
 
# Step 1 — Standardise column names: lower_snake_case
df_sales.columns = (df_sales.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_', regex=False)
    .str.replace('-', '_', regex=False))
 
# Step 2 — Drop rows with missing amount or qty
df_sales.dropna(subset=['amount', 'qty'], inplace=True)
 
# Step 3 — Cast amount to float, qty to int
df_sales['amount'] = pd.to_numeric(df_sales['amount'], errors='coerce')
df_sales['qty']    = pd.to_numeric(df_sales['qty'], errors='coerce').fillna(0).astype(int)
 
# Step 4 — Derived column: revenue_per_unit
df_sales['revenue_per_unit'] = (df_sales['amount'] / df_sales['qty'].replace(0, np.nan)).round(2)
 
# Step 5 — Filter 1: Only Shipped & Delivered orders
df_delivered = df_sales[df_sales['status'].str.lower().str.contains('shipped|delivered', na=False)]
print(f'Delivered orders: {len(df_delivered)}')
 
# Step 6 — Filter 2: B2B orders only, sorted by amount descending
df_b2b = (df_sales[df_sales['b2b'] == True]
           .sort_values('amount', ascending=False)
           .reset_index(drop=True))
print(f'B2B orders: {len(df_b2b)}')
 
# Step 7 — Filter 3: Top 10 categories by total revenue
top_categories = (df_sales
    .groupby('category')['amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
    .rename(columns={'amount': 'total_revenue'}))
 
# Step 8 — LOAD: Export three CSV files
df_delivered.to_csv('sales_delivered.csv', index=False)
df_b2b.to_csv('sales_b2b.csv', index=False)
top_categories.to_csv('sales_top_categories.csv', index=False)
print('3 CSV files exported.')


Key Concepts

  Task 5  Power Query ETL — FIFA 24 Player Statistics CSV   ✔ SOLVED  


Objective
Use Microsoft Excel Power Query with M Language to perform a complete ETL pipeline on the FIFA 24 CSV: load, type-cast, filter top players, add a tier column, group by position, and load to Excel tables.


Full M Language Solution
// Task 5 — FIFA 24 Players: Full Power Query ETL
let
    // ── EXTRACT ─────────────────────────────────────────────────
    Source = Csv.Document(
        File.Contents("C:\lab7_data\male_players.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
 
    // ── TRANSFORM: Set data types ────────────────────────────────
    Typed = Table.TransformColumnTypes(Headers, {
        {"overall",         Int64.Type},
        {"potential",       Int64.Type},
        {"age",             Int64.Type},
        {"height_cm",       Int64.Type},
        {"weight_kg",       Int64.Type},
        {"value_eur",       Int64.Type},
        {"wage_eur",        Int64.Type},
        {"pace",            Int64.Type},
        {"shooting",        Int64.Type},
        {"passing",         Int64.Type},
        {"dribbling",       Int64.Type},
        {"short_name",      type text},
        {"nationality_name",type text},
        {"club_name",       type text},
        {"player_positions",type text}
    }),
 
    // ── TRANSFORM: Remove blank rows ─────────────────────────────
    NoNulls = Table.SelectRows(Typed,
                  each [short_name] <> null and [overall] <> null),
 
    // ── TRANSFORM: Filter — only players with overall >= 75 ──────
    TopPlayers = Table.SelectRows(NoNulls,
                     each [overall] >= 75),
 
    // ── TRANSFORM: Add Player_Tier column ────────────────────────
    AddTier = Table.AddColumn(TopPlayers, "player_tier",
                  each if [overall] >= 88 then "Elite"
                       else if [overall] >= 82 then "Gold"
                       else if [overall] >= 75 then "Silver"
                       else "Bronze",
                  type text),
 
    // ── TRANSFORM: Add value in millions ─────────────────────────
    AddValueM = Table.AddColumn(AddTier, "value_eur_millions",
                    each Number.Round([value_eur] / 1000000, 2),
                    type number),
 
    // ── TRANSFORM: Keep only needed columns ──────────────────────
    SelectCols = Table.SelectColumns(AddValueM, {
                     "short_name", "player_positions", "overall",
                     "potential", "age", "nationality_name",
                     "club_name", "league_name",
                     "player_tier", "value_eur_millions",
                     "pace", "shooting", "passing",
                     "dribbling", "defending"}),
 
    // ── LOAD: Sort by overall descending ─────────────────────────
    Sorted = Table.Sort(SelectCols,
                 {{"overall", Order.Descending}})
in
    Sorted


Key M Functions Used

  3.  Tasks 6 – 10   ⚙ UNSOLVED — Student Exercises

  Task 6  Missing Value Strategy — COVID-19 Vaccination Data   ⚙ UNSOLVED  


Background
Time-series health datasets often have systematic gaps — days where no report was filed. Choosing the right missing value strategy (forward-fill, backward-fill, interpolation, or dropping) is a critical TRANSFORM decision that affects downstream analysis accuracy.

Requirements — Complete All Steps

Starter Code Skeleton — Fill in the Blanks
# ── Task 6: Missing Value Strategy — COVID Vaccinations ─────────
df_vax = pd.read_csv('country_vaccinations.csv',
                      encoding='utf-8',
                      parse_dates=[_______])
 
# Step 1 — Missing value % per column
null_pct = (df_vax.isnull().sum() / len(df_vax) * 100).round(2)
print(null_pct)
 
# Step 2 — Forward fill cumulative columns within each country
cum_cols = ['total_vaccinations', 'people_vaccinated', 'people_fully_vaccinated']
df_vax = df_vax.sort_values(['country', 'date'])
df_vax[cum_cols] = df_vax.groupby('_______')[cum_cols].transform(lambda x: x._______())
 
# Step 3 — Fill daily_vaccinations with country-level median
# Reason: _______  (write your explanation here as a comment)
df_vax['daily_vaccinations'] = df_vax.groupby('country')['daily_vaccinations'] \
    .transform(lambda x: x.fillna(x._______))
 
# Step 4 — Derived column: vaccination rate %
df_vax['vacc_rate_pct'] = (df_vax['_______'] / df_vax['_______'] * 100).round(2)
# Handle division by zero:
df_vax.loc[df_vax['total_vaccinations'] == 0, 'vacc_rate_pct'] = _______
 
# Step 5 — Filter rows where total_vaccinations is not null
before = len(df_vax)
df_vax = df_vax[df_vax['_______'].notna()]
print(f'Rows before: {before}, after: {len(df_vax)}')
 
# Step 6 — doses_category column
conditions = [
    df_vax['total_vaccinations'] > _______,
    df_vax['total_vaccinations'].between(_______, _______),
    df_vax['total_vaccinations'] < _______
]
df_vax['doses_category'] = np.select(conditions, ['High','Medium','Low'], default='Unknown')
 
# Step 7 — Export clean CSV
df_vax.to_csv('_______', index=False)
 
# Step 7b — Country summary CSV
country_summary = df_vax.groupby('country').agg(
    max_total_vaccinations = ('total_vaccinations', '_______'),
    max_vacc_rate_pct       = ('vacc_rate_pct',       '_______'),
    latest_date             = ('date',                '_______')
).reset_index()
country_summary.to_csv('vaccinations_country_summary.csv', index=False)


  Task 7  Date-Time Manipulation — NYC Yellow Taxi Trips   ⚙ UNSOLVED  


Background
DateTime manipulation is one of the most important ETL transformation skills. This task focuses entirely on extracting, computing, and aggregating datetime-derived features from the NYC Taxi dataset to uncover hourly and weekly demand patterns.

Requirements — Complete All Steps

Hints


  Task 8  Merge Multiple CSVs — Global Superstore Orders   ⚙ UNSOLVED  


Background
The Global Superstore dataset comes as an Excel file, but once exported to CSV it splits into three separate files: Orders, Returns, and People. Merging multiple CSV files is a fundamental ETL EXTRACT and TRANSFORM skill — mirroring real-world scenarios where data arrives from separate systems.


Requirements — Complete All Steps

Reusable Function Skeleton
# ── Task 8: Merge Multiple CSVs — Global Superstore ─────────────
 
# Step 2 — Define reusable column cleaning function
def clean_cols(df):
    """Convert all column names to lower_snake_case."""
    df.columns = (df.columns
        .str.strip()
        .str.lower()
        .str.replace(' ', '_', regex=False)
        .str.replace('-', '_', regex=False)
        .str.replace('/', '_', regex=False))
    return df
 
# Load and clean
df_orders  = clean_cols(pd.read_csv('Orders.csv',  encoding='latin-1'))
df_returns = clean_cols(pd.read_csv('Returns.csv', encoding='latin-1'))
df_people  = clean_cols(pd.read_csv('People.csv',  encoding='latin-1'))
 
# Step 3 — LEFT JOIN: Orders + Returns
df_returns['is_returned'] = _______  # True for all rows in Returns
df_merged = pd.merge(_______, df_returns[['order_id', 'is_returned']],
                      on='_______', how='_______')
df_merged['is_returned'] = df_merged['is_returned'].fillna(_______)
 
# Step 4 — LEFT JOIN: result + People
df_merged = pd.merge(_______, df_people,
                      on='_______', how='_______')
 
# Step 5 — Profit margin
df_merged['profit_margin_pct'] = _______
 
# Step 6 — Top 5 customers by total profit
top_customers = df_merged.groupby('_______')['profit'].sum() \
    .sort_values(ascending=False).head(5)
print(top_customers)
 
# Step 7 — Loss-making discounted orders
loss_orders = df_merged[(_______) & (_______)].copy()
print(f'Loss-making discounted orders: {len(loss_orders)}')
loss_orders.to_csv('loss_discounts.csv', index=False)
 
# Step 8 — Export merged dataset
df_merged.to_csv('superstore_merged.csv', index=_______)


  Task 9  Pivot & Reshape — Crop Yield Analysis by Country & Crop   ⚙ UNSOLVED  


Background
Pivoting transforms long-format data (one row per observation) into wide-format (one row per entity, multiple columns for periods or categories). This is frequently required for Excel dashboards, cross-tabulations, and time-series comparisons. You will also practice Power Query M pivoting in this task.

Requirements — Complete All Steps

Pivot Table Hint
# ── Task 9: Pivot Table — Crop Yield ───────────────────────────
 
# Step 3 — Get top 5 crops
top5_crops = df_crop['crop'].value_counts().head(5).index.tolist()
df_top5 = df_crop[df_crop['crop'].isin(_______)].copy()
 
# Step 4 — Create pivot table
pivot = pd.pivot_table(
    df_top5,
    index  = '_______',      # rows
    columns= '_______',      # columns
    values = '_______',      # cell values
    aggfunc= '_______'       # aggregation
).round(0).fillna(0).reset_index()
 
# Flatten multi-level column index (if present)
pivot.columns.name = None
 
# Step 5 — Best crop per country
crop_cols = [c for c in pivot.columns if c != 'country']
pivot['best_crop'] = pivot[crop_cols].idxmax(axis=_______)
 
# Step 6 — Total average yield
pivot['total_avg_yield'] = pivot[crop_cols].sum(axis=_______)
 
# Step 7 — Sort and export
pivot = pivot.sort_values('_______', ascending=False)
pivot.to_csv('crop_pivot.csv', index=_______)


  Task 10  Capstone ETL Pipeline — Student Exam Performance   ⚙ UNSOLVED  


Background
This capstone task requires a complete, well-documented ETL pipeline from raw CSV to a set of polished output CSV files. You must demonstrate all skills from Tasks 1–9 applied to a single dataset, plus write a reflective analysis.

Requirements — Complete All Steps

Complete Marking Rubric — Task 10 (60 Marks + 10 Bonus)


  4.  Quick Reference — Pandas CSV Cheat Sheet

Reading CSVs

Writing CSVs

Key Transform Functions

  5.  Submission Checklist


☐  1.  Jupyter Notebook (.ipynb) — labelled cells for Tasks 1–10, runs without errors
☐  2.  Task 1 output: initial inspection printed (shape, dtypes, nulls)
☐  3.  Task 2 output: happiness_clean.csv
☐  4.  Task 3 output: aqi_city_summary.csv and aqi_monthly_trend.csv
☐  5.  Task 4 output: sales_delivered.csv, sales_b2b.csv, sales_top_categories.csv
☐  6.  Task 5 output: FIFA24_TopPlayers sheet visible in Excel (screenshot in notebook)
☐  7.  Task 6 output: vaccinations_clean.csv and vaccinations_country_summary.csv
☐  8.  Task 7 output: taxi_clean.csv, hourly_patterns.csv, daily_patterns.csv
☐  9.  Task 8 output: superstore_merged.csv and loss_discounts.csv
☐  10.  Task 9 output: crop_pivot.csv
☐  11.  Task 10 output: students_clean.csv, education_summary.csv, prep_gender_summary.csv, score_pivot.csv, data_quality_report.csv
☐  12.  Task 10: Written reflection Markdown cell — minimum 150 words
☐  13.  All CSV files exported with index=False
☐  14.  All code cells produce output (no silent cells)

─  End of Lab 7  ─
Data Analytics Module 2  •  Lab 7: Data Manipulation — Import, Store & Export  •  CSV Format  •  May 2026