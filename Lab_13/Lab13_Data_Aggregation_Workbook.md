# 📘 Lab 13 Code Ownership Workbook: "Data Aggregation"
**Analyst:** Rai Abdul Rehman
**Lab Title:** Lab 13 — Data Aggregation using Python and Excel
**Tooling Environment:** Marimo Notebook (`lab13_aggregation.py`) and Microsoft Excel

---

## 🕵️‍♂️ Day 2 Professional Workflow Rules
*   **The Muscle Memory Rule:** No copy-pasting code cells. You type every single character yourself.
*   **The 5-Minute Rule:** If stuck for more than 5 minutes on a syntax error, write a specific question to the AI.
*   **The Socratic Rule:** Discover the structure, understand the layers, write the solution.

---

## 🏗️ Phase 0: Setup Checklist
- [ ] Terminal opened in `A:\Data_Analytics_2.0`
- [ ] Command `marimo edit "New Labs/Lab_13/lab13_aggregation.py"` executed successfully
- [ ] Verify datasets exist in `A:\Data_Analytics_2.0\New Labs\Lab_13\Datasets\`
    - `Superstore.csv` (Retail sales)
    - `netflix_titles.csv` (Media records)
    - `most_subscribed_youtube_channels.csv` (YouTube statistics)
    - `StudentsPerformance.csv` (Student grades)

**My Setup Notes/Hiccups:**
*(Write down any terminal issues or file path errors you encountered here)*


---

## 🟢 Part A — Python Aggregation Tasks

### 📍 Task 1: Load the Superstore dataset into Python.
*Execute your loading code in Marimo. Write your code structure below:*
*   *My Code Structure:*
```python
df = pd.read_csv(r"A:\Data_Analytics_2.0\New Labs\Lab_13\Datasets\Superstore.csv", encoding= 'windows-1252')
```

### 📍 Task 2: Display total rows, total columns, and column names.
*Run the diagnostic attributes and list the results:*
*   **Total Rows:** _________________
*   **Total Columns:** _________________
*   **Key Column Names Identified:** _________________

### 📍 Task 3: Calculate total sales revenue.
*Run the sum aggregation on the sales column:*
*   **Total Sales Revenue:** $_________________
*   *My Code Structure:*
```python
# Write your sum calculation here
```

### 📍 Task 4: Find average profit per category.
*Run your Category GroupBy average profit calculation:*
*   **Average Profit per Category:**
    *   Furniture: $_________________
    *   Office Supplies: $_________________
    *   Technology: $_________________
*   *My Code Structure:*
```python
# Write your groupby category profit mean code here
```

### 📍 Task 5: Group data by Region and calculate Total Sales and Average Profit.
*Group by Region and calculate multiple aggregations:*

| Region | Total Sales ($) | Average Profit ($) |
| ------ | --------------- | ------------------ |
| Central | _______________ | __________________ |
| East | _______________ | __________________ |
| South | _______________ | __________________ |
| West | _______________ | __________________ |

*   *My Code Structure:*
```python
# Write your groupby region multi-agg code here
```

### 📍 Task 6: Find the top 5 customers by total purchase amount.
*Run your customer sales grouping, sorting, and slicing:*

1. _________________ ($_________________)
2. _________________ ($_________________)
3. _________________ ($_________________)
4. _________________ ($_________________)
5. _________________ ($_________________)

*   *My Code Structure:*
```python
# Write your top customers code here
```

### 📍 Task 7: Aggregate sales by Year (extract year from Order Date).
*Convert to datetime, extract order year, and sum sales:*

| Year | Total Sales ($) |
| ---- | --------------- |
| 2014 | _______________ |
| 2015 | _______________ |
| 2016 | _______________ |
| 2017 | _______________ |

*   *My Code Structure:*
```python
# Write your datetime conversion, extraction, and sales sum groupby here
```

### 📍 Task 8: Merge Students Performance dataset and calculate average Math and Reading scores grouped by Gender.
*Load StudentsPerformance.csv and group scores by gender:*

| Gender | Average Math Score | Average Reading Score |
| ------ | ------------------ | --------------------- |
| female | __________________ | _____________________ |
| male   | __________________ | _____________________ |

*   *My Code Structure:*
```python
# Write your student performance groupby here
```

### 📍 Task 9: Find number of Netflix titles per Type and Release Year.
*Find how many movie vs TV show titles Netflix released in 2020:*
*   **Movies (2020):** _________________
*   **TV Shows (2020):** _________________
*   *My Code Structure:*
```python
# Write your netflix multi-key groupby here
```

### 📍 Task 10: Create Pivot Table: Rows → Category, Columns → Region, Values → Sales.
*Generate the cross-tab pivot table:*

| Category | Central Sales ($) | East Sales ($) | South Sales ($) | West Sales ($) |
| -------- | ----------------- | -------------- | --------------- | -------------- |
| Furniture | _______________ | ______________ | _______________ | ______________ |
| Office Supplies | _______________ | ______________ | _______________ | ______________ |
| Technology | _______________ | ______________ | _______________ | ______________ |

*   *My Code Structure:*
```python
# Write your pivot table code here
```

### 📍 Task 11: Calculate maximum and minimum subscriber counts from YouTube dataset.
*Inspect subscriber boundaries from the YouTube dataset:*
*   **Maximum Subscribers:** _________________
*   **Minimum Subscribers:** _________________
*   *My Code Structure:*
```python
# Write your YouTube subscribers max and min code here
```

### 📍 Task 12: Find channel category having highest average views.
*Run views grouping and sorting:*
*   **Channel Category with Highest Average Views:** _________________ (Average Views: _________________)
*   *My Code Structure:*
```python
# Write your YouTube views analysis code here
```

---

## 🟢 Part B — Excel Aggregation Tasks

### 📍 Task 13: Create Pivot Table: Rows → Category, Values → Total Sales.
- [ ] Pivot Table successfully constructed in Excel. Category placed in Rows, Sum of Sales in Values.

### 📍 Task 14: Using Excel functions calculate SUM, AVERAGE, COUNT, MAX, MIN for Profit column.
*Run Excel formulas in your profit sheet:*
*   `SUM` Profit: `=SUM(___________)` ➔ Value: _________________
*   `AVERAGE` Profit: `=AVERAGE(___________)` ➔ Value: _________________
*   `COUNT` Orders: `=COUNT(___________)` ➔ Value: _________________
*   `MAX` Profit: `=MAX(___________)` ➔ Value: _________________
*   `MIN` Profit: `=MIN(___________)` ➔ Value: _________________

### 📍 Task 15: Filter dataset to show Orders with Profit > 100 and Region = West. Create summarized table.
- [ ] Filter applied in Excel sheet. Total filtered orders matching criteria: _________________

---

## 💬 Executive Summary & Interpretation
*Write your 5-6 line summary of the Superstore dataset's financial health, as required for submission. (Focus on: Where is the money being made, where are the weak spots, and where is the leak?)*

1. __________________________________________________________________________________
2. __________________________________________________________________________________
3. __________________________________________________________________________________
4. __________________________________________________________________________________
5. __________________________________________________________________________________
6. __________________________________________________________________________________

---

## 🚀 Socratic Interview Prep Answers
*Write your answers to the Socratic questions in the Guide:*

*   **Answer 1:** ___________________________________________________________________________
*   **Answer 2:** ___________________________________________________________________________

---
*End of Lab 13 Workbook*
