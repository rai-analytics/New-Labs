# Lab 12 Google Colab Copy-Paste Notebook Blueprint (Challenges 11-15 Only)

This document contains pre-formatted text and code blocks for **exactly the 5 unsolved challenges (Tasks 11 to 15)** of Lab 12. Since Tasks 1 to 10 are already fully solved in your Excel sheet, you only need to copy-paste and run these 5 challenges in your Google Colab notebook!

Make sure to upload these 5 files into your Google Colab session files before running the code cells:
1. `DelayedFlights.csv`
2. `pokemon.csv`
3. `ratings_batch1.csv`
4. `ratings_batch2.csv`
5. `all_stocks_5yr.csv`
6. `WA_Fn-UseC_-HR-Employee-Attrition.csv`

---

### [Colab Cell 1: TEXT]
```markdown
# Lab 12: Data Organization Challenges (Tasks 11-15)
**Student:** Rai Analytics  
**Course:** Data Analytics 2.0  
**Focus:** Solving Unsolved Code Challenges using Real-World Datasets
```

---

### [Colab Cell 2: CODE]
```python
# Setup the environment and libraries
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("Environment setup complete! All advanced libraries loaded and ready.")
```

---

### [Colab Cell 3: TEXT]
```markdown
## Task 11 [CHALLENGE] — Multi-Level Sort of Flight On-Time Data
**Objective:** Load the real `DelayedFlights.csv` dataset, drop missing delays, perform a multi-key sort (UniqueCarrier A-Z, Month 1-12, and ArrDelay largest first), select key columns, and export the top 500 records to an Excel workbook.
```

---

### [Colab Cell 4: CODE]
```python
# Load DelayedFlights dataset (low_memory=False prevents warnings on large columns)
df_flights = pd.read_csv('DelayedFlights.csv', low_memory=False)
print(f"Original shape: {df_flights.shape}")

# 1. Drop rows where ArrDelay is missing
df_flights_clean = df_flights.dropna(subset=['ArrDelay']).copy()

# 2. Multi-level sort: Carrier ASC, Month ASC, ArrDelay DESC
df_flights_sorted = df_flights_clean.sort_values(
    by=['UniqueCarrier', 'Month', 'ArrDelay'],
    ascending=[True, True, False]
)

# 3. Select columns of interest
selected_flight_cols = ['UniqueCarrier', 'Month', 'FlightNum', 'ArrDelay', 'Origin', 'Dest']
df_flights_final = df_flights_sorted[selected_flight_cols]

# 4. Export top 500 rows to Excel
output_flights_file = 'sorted_flights.xlsx'
df_flights_final.head(500).to_excel(output_flights_file, index=False)

print(f"Processed shape: {df_flights_final.shape}")
print("\n--- Multi-Level Sorted Delay Preview (Top 10) ---")
display(df_flights_final.head(10))
```

---

### [Colab Cell 5: TEXT]
```markdown
## Task 12 [CHALLENGE] — Filter & Slice Pokemon Stats
**Objective:** Load `pokemon.csv`, filter for Pokemon that are both Legendary (`is_legendary == 1`) and have high attack scores (`attack > 100`), sort by total stats descending, select specific columns using `.loc[]`, and display the top 10 records using `.iloc[:10]`.
```

---

### [Colab Cell 6: CODE]
```python
# Load the Pokemon stats dataset
df_pokemon = pd.read_csv('pokemon.csv')
print(f"Total Pokemon Loaded: {len(df_pokemon)}")

# 1. Create a boolean mask: is_legendary == 1 AND attack > 100
mask_pokemon = (df_pokemon['is_legendary'] == 1) & (df_pokemon['attack'] > 100)
df_poke_filtered = df_pokemon[mask_pokemon].copy()

# 2. Sort by total stats descending
df_poke_sorted = df_poke_filtered.sort_values(by='total', ascending=False)

# 3. Select specific columns using .loc
columns_to_select = ['name', 'type1', 'attack', 'defense', 'sp_attack', 'total']
df_poke_sliced = df_poke_sorted.loc[:, columns_to_select]

# 4. Slice to the top 10 with .iloc
df_poke_top10 = df_poke_sliced.iloc[:10]

print(f"Total meeting criteria: {len(df_poke_sliced)}")
print("\n--- Top 10 High-Attack Legendary Pokemon ---")
display(df_poke_top10)
```

---

### [Colab Cell 7: TEXT]
```markdown
## Task 13 [CHALLENGE] — Append & Deduplicate Movie Ratings
**Objective:** Load two separate rating CSV files. Concatenate them using `pd.concat()`, sort by timestamp descending so that the most recent ratings appear first, and use `drop_duplicates(keep='first')` to keep only the newest rating per userId-movieId pair.

> 📝 **Analyst Insight (Movie Ratings Scale):** In this dataset, the `rating` column represents stars awarded on a **5-star scale** (from 0.5 to 5.0). Adding this standard scale reference makes the numerical observations easy to interpret for business reporting!
```

---

### [Colab Cell 8: CODE]
```python
# Load the rating batches (low_memory=False handles large scale files warning-free)
df_ratings_batch1 = pd.read_csv('ratings_batch1.csv', low_memory=False)
df_ratings_batch2 = pd.read_csv('ratings_batch2.csv', low_memory=False)

print(f"Batch 1 row count: {len(df_ratings_batch1):,}")
print(f"Batch 2 row count: {len(df_ratings_batch2):,}")

# 1. Concatenate both batches
df_ratings_combined = pd.concat([df_ratings_batch1, df_ratings_batch2], ignore_index=True)
print(f"Combined row count: {len(df_ratings_combined):,}")

# 2. Sort by timestamp descending (newest ratings first)
df_ratings_sorted = df_ratings_combined.sort_values(by='timestamp', ascending=False)

# 3. Drop duplicates on ['userId', 'movieId'], keeping the first (most recent) record
df_ratings_clean = df_ratings_sorted.drop_duplicates(subset=['userId', 'movieId'], keep='first')

# 4. Print comparative counts
duplicates_removed = len(df_ratings_combined) - len(df_ratings_clean)
print(f"\nRemoved {duplicates_removed:,} duplicate rating entries.")
print(f"Kept {len(df_ratings_clean):,} unique movie rating entries.")
```

---

### [Colab Cell 9: TEXT]
```markdown
## Task 14 [CHALLENGE] — Transpose & Rename Stock Prices
**Objective:** Load the S&P 500 stock database. Pivot the data into wide-format (dates as index, stocks as columns, close prices as values), transpose so stocks become rows and dates become columns, name the index 'Stock', preview with `iloc[:5, :5]`, and calculate the top 10 highest-average stocks.
```

---

### [Colab Cell 10: CODE]
```python
# Load the dataset
df_stocks = pd.read_csv('all_stocks_5yr.csv')
print(f"Stock records loaded: {len(df_stocks):,}")

# 1. Pivot to wide format
df_stocks_wide = df_stocks.pivot(index='date', columns='Name', values='close')

# 2. Transpose so stocks become rows and dates become columns
df_stocks_transposed = df_stocks_wide.T

# 3. Name the index 'Stock'
df_stocks_transposed.index.name = 'Stock'

# 4. Display a 5x5 preview
print("\n--- 5x5 Grid Slicing Preview ---")
display(df_stocks_transposed.iloc[:5, :5])

# 5. Challenge: Calculate mean price per stock and find the top 10 highest-average tickers
mean_stock_prices = df_stocks_transposed.mean(axis=1).sort_values(ascending=False)
print("\n--- Top 10 Highest-Value Stocks (Mean Price) ---")
display(mean_stock_prices.head(10))
```

---

### [Colab Cell 11: TEXT]
```markdown
## Task 15 [CHALLENGE] — Truncate & Export HR Employee Data
**Objective:** Load the HR Employee Attrition dataset, filter for high job satisfaction (JobSatisfaction >= 3) AND comfortable monthly income (MonthlyIncome > 5000), keep exactly 20 most relevant columns, and export to an Excel file with styled headers (bold, white text, blue background, auto-fitted widths).

> 💼 **Analyst Jargon Buster (What is Attrition?):** In corporate HR analytics, **Attrition** refers to **employee turnover**—specifically, whether an employee resigned or left the company (`Attrition = Yes`) or is still actively working there (`Attrition = No`). Defining this jargon is key to turning raw data into clear business insights!
```

---

### [Colab Cell 12: CODE]
```python
# Load the HR Attrition dataset
df_hr = pd.read_csv('WA_Fn-UseC_-HR-Employee-Attrition.csv')
print(f"Total HR records loaded: {len(df_hr)}")

# 1. Filter: JobSatisfaction >= 3 AND MonthlyIncome > 5000
mask_hr = (df_hr['JobSatisfaction'] >= 3) & (df_hr['MonthlyIncome'] > 5000)
df_hr_filtered = df_hr[mask_hr].copy()

# 2. Select 20 relevant columns of your choice
selected_hr_columns = [
    'Age', 'Attrition', 'Department', 'Gender', 'JobRole', 'MaritalStatus', 
    'Education', 'EducationField', 'JobSatisfaction', 'MonthlyIncome', 
    'PercentSalaryHike', 'PerformanceRating', 'YearsAtCompany', 'YearsInCurrentRole', 
    'YearsSinceLastPromotion', 'YearsWithCurrManager', 'TotalWorkingYears', 
    'WorkLifeBalance', 'NumCompaniesWorked', 'OverTime'
]
df_hr_final = df_hr_filtered[selected_hr_columns]
print(f"Filtered records meeting criteria: {len(df_hr_final)}")

# 3. Export to Excel
output_hr_file = 'hr_filtered.xlsx'
df_hr_final.to_excel(output_hr_file, index=False)
print(f"Basic data exported to '{output_hr_file}'. Now styling sheets...")

# 4. Use openpyxl to apply premium styles to the exported report
import openpyxl
from openpyxl.styles import Font, PatternFill

# Load workbook
wb = openpyxl.load_workbook(output_hr_file)
ws = wb.active

# Define premium styles
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="2E75B6", end_color="2E75B6", fill_type="solid") # Dark Blue Fill

# Style header row (Row 1)
for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill

# Auto-fit column widths dynamically to prevent clipping
for col in ws.columns:
    max_len = max(len(str(cell.value or '')) for cell in col)
    col_letter = openpyxl.utils.get_column_letter(col[0].column)
    ws.column_dimensions[col_letter].width = max(max_len + 3, 12)

# Save the beautifully styled Excel report
wb.save(output_hr_file)
print("STATUS: SUCCESS! Beautiful, styled HR Report generated successfully.")
```
