# 📖 Lab 14 Guide: Data Aggregation
**Lab Topic:** Data Aggregation using Python and Excel
**Tooling Environment:** Python (Pandas) and Microsoft Excel

---

## 🟢 Part A — Python Aggregation Tasks

### 📍 Task 1: Load the Superstore dataset into Python.
* **Business Story:** Load your transaction ledger (`Superstore.csv`) into memory.
* **Python Code:**
  ```python
  import pandas as pd
  df_superstore = pd.read_csv("Superstore.csv", encoding="windows-1252")
  ```
  *(Note: Using `windows-1252` encoding prevents encoding errors with this file).*

---

### 📍 Task 2: Display total rows, total columns, and column names.
* **Business Story:** Check the size and column headings of the dataset.
* **Python Code:**
  ```python
  print("Rows & Columns:", df_superstore.shape)
  print("Columns:", df_superstore.columns.tolist())
  ```

---

### 📍 Task 3: Calculate total sales revenue.
* **Business Story:** Calculate the overall baseline revenue of the store.
* **Python Code:**
  ```python
  total_sales = df_superstore['Sales'].sum()
  print("Total Sales: $", total_sales)
  ```

---

### 📍 Task 4: Find average profit per category.
* **Business Story:** Find the average profitability of each broad category of products.
* **Python Code:**
  ```python
  df_superstore.groupby('Category')['Profit'].mean()
  ```

---

### 📍 Task 5: Group data by Region and calculate Total Sales and Average Profit.
* **Business Story:** Find the sales and margins for each geographic sales region.
* **Python Code:**
  ```python
  df_superstore.groupby('Region')[['Sales', 'Profit']].agg({'Sales': 'sum', 'Profit': 'mean'})
  ```

---

### 📍 Task 6: Find the top 5 customers by total purchase amount.
* **Business Story:** Identify your most valuable key account buyers.
* **Python Code:**
  ```python
  df_superstore.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(5)
  ```

---

### 📍 Task 7: Aggregate sales by Year (extract year from Order Date).
* **Business Story:** Check the growth of sales year-over-year.
* **Python Code:**
  ```python
  # Convert to datetime and extract year
  df_superstore['Order Date'] = pd.to_datetime(df_superstore['Order Date'])
  df_superstore['Order_Year'] = df_superstore['Order Date'].dt.year

  # Aggregate
  df_superstore.groupby('Order_Year')['Sales'].sum()
  ```

---

### 📍 Task 8: Merge Students Performance dataset and calculate average Math and Reading scores grouped by Gender.
* **Business Story:** Group scores by student demographics to inspect test performance.
* **Python Code:**
  ```python
  df_students = pd.read_csv("StudentsPerformance.csv")
  df_students.groupby('gender')[['math score', 'reading score']].mean()
  ```

---

### 📍 Task 9: Find number of Netflix titles per Type and Release Year.
* **Business Story:** Count titles in the catalog broken down by category (Movie vs. TV Show) and year.
* **Python Code:**
  ```python
  df_netflix = pd.read_csv("netflix_titles.csv")
  df_netflix.groupby(['type', 'release_year']).size()
  ```

---

### 📍 Task 10: Create Pivot Table: Rows → Category, Columns → Region, Values → Sales.
* **Business Story:** Build a cross-tabulated matrix showing sales revenue by Category and Region.
* **Python Code:**
  ```python
  pd.pivot_table(df_superstore, values='Sales', index='Category', columns='Region', aggfunc='sum')
  ```

---

### 📍 Task 11: Calculate maximum and minimum subscriber counts from YouTube dataset.
* **Business Story:** Find the absolute ceiling and floor of global channel subscriber counts.
* **Python Code:**
  ```python
  df_youtube = pd.read_csv("most_subscribed_youtube_channels.csv")
  # Clean subscribers string (remove commas) and convert to numeric
  df_youtube['subscribers_num'] = df_youtube['subscribers'].str.replace(',', '').astype(float)

  print("Max Subscribers:", df_youtube['subscribers_num'].max())
  print("Min Subscribers:", df_youtube['subscribers_num'].min())
  ```

---

### 📍 Task 12: Find channel category having highest average views.
* **Business Story:** Identify which content genre captures the most consumer attention on average.
* **Python Code:**
  ```python
  # Clean video views string (remove commas) and convert to numeric
  df_youtube['video_views_num'] = df_youtube['video views'].astype(str).str.replace(',', '').astype(float)

  df_youtube.groupby('category')['video_views_num'].mean().sort_values(ascending=False).head(1)
  ```

---

## 🔵 Part B — Excel Aggregation Tasks

For these tasks, open `Lab14_Data_Aggregation.xlsx` (or the Superstore CSV in Excel).

### 📍 Task 13: Create Pivot Table: Rows → Category, Values → Total Sales.
1. **Select Data:** Click anywhere inside your Superstore data sheet.
2. **Insert Pivot Table:** Go to **Insert** -> **PivotTable** and click **OK** to place it on a new sheet.
3. **Configure Fields:**
   * In the PivotTable Fields pane on the right:
   * Drag the **`Category`** field into the **Rows** area.
   * Drag the **`Sales`** field into the **Values** area (ensure it says *Sum of Sales*).

---

### 📍 Task 14: Using Excel functions calculate SUM, AVERAGE, COUNT, MAX, MIN for Profit column.
Assuming your `Profit` column is column **U** (from `U2` down to the end of the data, e.g., `U9995`):
* **SUM:** `=SUM(U:U)` or `=SUM(U2:U9995)`
* **AVERAGE:** `=AVERAGE(U:U)` or `=AVERAGE(U2:U9995)`
* **COUNT:** `=COUNT(U:U)` or `=COUNT(U2:U9995)`
* **MAX:** `=MAX(U:U)` or `=MAX(U2:U9995)`
* **MIN:** `=MIN(U:U)` or `=MIN(U2:U9995)`

*Tip: Type these formulas in empty cells next to or below your main table.*

---

### 📍 Task 15: Filter dataset to show Orders with Profit > 100 and Region = West. Create summarized table.
1. **Turn on Filters:** Select the header row of your main sheet and click **Data** -> **Filter** (or press `Ctrl + Shift + L`).
2. **Filter by Region:** Click the filter arrow next to **`Region`**, uncheck "Select All", check **`West`**, and click **OK**.
3. **Filter by Profit:** Click the filter arrow next to **`Profit`**, select **Number Filters** -> **Greater Than**, type **`100`**, and click **OK**.
4. **Summarize:** Copy the resulting filtered table, paste it onto a new worksheet, and calculate the sum/average of the filtered sales/profit columns.
