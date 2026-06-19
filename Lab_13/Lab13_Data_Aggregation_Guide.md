# 📖 Lab 13 Socratic Guide: "Data Aggregation"
**Lab Topic:** Data Aggregation using Python and Excel
**Tooling Environment:** Marimo Notebook (`lab13_aggregation.py`) and Microsoft Excel

Welcome to the operating room, Rehman! Today, you are stepping into the shoes of a **Fractional RevOps Consultant**. You are no longer just looking at rows and columns; you are scanning corporate transactions for profit leakage, finding out where the sales team is discounting too heavily, and identifying which products are draining company resources.

To ensure your work aligns perfectly with your instructor's grading guidelines, this guide is structured **exactly** according to the tasks defined in your Lab 13 syllabus document. Open this side-by-side with your **[Lab13_Data_Aggregation_Workbook.md](file:///A:/Data_Analytics_2.0/New%20Labs/Lab_13/Lab13_Data_Aggregation_Workbook.md)** in Obsidian, and let's build the muscle memory!

---

## 🟢 Part A — Python Aggregation Tasks

### 📍 Task 1: Load the Superstore dataset into Python.
*   **The Business Story:** Imagine a major North American retail chain has hired you because their margins are slipping. They've handed you their transaction ledger (`Superstore.csv`). Before you do any math, you must load it into active memory.
*   **Syntax Blueprint:**
    Use your standard reading tool from Pandas to ingest `Datasets/Superstore.csv`. Remember to name your DataFrame something unique like `df_superstore` instead of `df` to avoid Marimo redefinition errors in other cells!

### 📍 Task 2: Display total rows, total columns, and column names.
*   **The Business Story:** Before doing surgeries on a patient, you must check their vitals. We need to verify how many orders (rows) are in this system and exactly what dimensions/attributes (columns) we have.
*   **Syntax Blueprint:**
    *   To get dimensions, look for the table property that returns a tuple of (rows, columns). *Remember: properties/attributes do not need parentheses `()`.*
    *   To see the column headers, look for the columns attribute.

### 📍 Task 3: Calculate total sales revenue.
*   **The Business Story:** We need a global baseline. How much money in total flowed through the cash registers?
*   **Syntax Blueprint:**
    Select the `'Sales'` column using single brackets, and apply the mathematical aggregation calculator that adds everything together (`.sum()`).
    *   *Layer 1 (Select Column):* `df_superstore['Sales']`
    *   *Layer 2 (Apply Calculator):* `.sum()`

### 📍 Task 4: Find average profit per category.
*   **The Business Story:** Some products bring in cash but drain profits. We want to know, on average, what each of our product categories (`Category`) contributes to our bottom line.
*   **Syntax Blueprint:**
    *   *Wait!* Because this requires looking at the average profit **per category**, we must split our table into groups before we calculate!
    *   We use the **GroupBy Split-Apply-Combine** engine:
        `df_superstore.groupby('Category')['Profit'].mean()`
    *   *Layer 1 (The Splitter):* `groupby('Category')` ➔ Separate rows by unique categories.
    *   *Layer 2 (The Target):* `['Profit']` ➔ Select the profit column from each group.
    *   *Layer 3 (The Calculator):* `.mean()` ➔ Calculate the average for each group.

### 📍 Task 5: Group data by Region and calculate Total Sales and Average Profit.
*   **The Business Story:** As a RevOps expert, you need to see where regional leakage is occurring. Is the East discounting too much? Is the South underperforming?
*   **Syntax Blueprint:**
    To run multiple calculators (Total Sales and Average Profit) on the same grouped data, we use the `.agg()` tool with a dictionary or list:
    `df_superstore.groupby('Region')[['Sales', 'Profit']].agg(['sum', 'mean'])`
    *   *Layer 1 (The Splitter):* `groupby('Region')`
    *   *Layer 2 (The Target List):* `[['Sales', 'Profit']]` (double brackets for multiple columns!)
    *   *Layer 3 (The Multi-Calculator):* `.agg(['sum', 'mean'])`

### 📍 Task 6: Find the top 5 customers by total purchase amount.
*   **The Business Story:** 80% of business revenue usually comes from 20% of high-value customers. Who are our top 5 key accounts?
*   **Syntax Blueprint:**
    We need to chain three steps together:
    1.  **Group & Sum:** Group by `'Customer Name'` and sum `'Sales'`.
    2.  **Sort:** Sort the resulting sales values descending so the biggest buyers sit at the top.
    3.  **Slice:** Use `.head(5)` to extract only the top 5 records.
    *   *Remember:* Save this into a new variable like `top_five_buyers` to keep Marimo happy.

### 📍 Task 7: Aggregate sales by Year (extract year from Order Date).
*   **The Business Story:** Is the company growing year-over-year? Before grouping by year, we must convert the text date strings into actual date objects.
*   **Syntax Blueprint:**
    1.  **Convert to DateTime:** Convert `'Order Date'` using `pd.to_datetime()`.
    2.  **Extract Year:** Create a new column `'Order_Year'` by pulling the `.dt.year` attribute.
    3.  **Group by Year:** Group by `'Order_Year'` and sum the `'Sales'` column.

### 📍 Task 8: Merge Students Performance dataset and calculate average Math and Reading scores grouped by Gender.
*   **The Business Story:** Imagine you are combining two departmental registers—one for Math and one for English—using a common key. We combine them side-by-side (like VLOOKUP), and then calculate averages.
*   **Syntax Blueprint:**
    1.  **Ingest Dataset:** Load the student performance dataset from `Datasets/StudentsPerformance.csv`.
    2.  **The Merge Concept:** Since this file already has genders and scores together, you can inspect it and group by `'gender'` to calculate average math and reading scores:
        `df_students.groupby('gender')[['math score', 'reading score']].mean()`

### 📍 Task 9: Find number of Netflix titles per Type and Release Year.
*   **The Business Story:** We want to analyze Netflix's production strategy. Are they shifting from Movies to TV Shows over the years?
*   **Syntax Blueprint:**
    To group by multiple keys, pass a **list** of columns to `groupby()`:
    `df_netflix.groupby(['type', 'release_year']).size()`
    *(Note: `.size()` counts how many rows fall into each combination).*

### 📍 Task 10: Create Pivot Table: Rows → Category, Columns → Region, Values → Sales.
*   **The Business Story:** The executive board wants a cross-tabulated view of sales. They want categories on the left, regions on top, and sales sums inside the grid.
*   **Syntax Blueprint:**
    We use the `pd.pivot_table()` tool:
    `pd.pivot_table(df_superstore, values='Sales', index='Category', columns='Region', aggfunc='sum')`
    *   *values:* What number goes inside the cells.
    *   *index:* What header sits on the rows (vertical axis).
    *   *columns:* What header sits on the columns (horizontal axis).
    *   *aggfunc:* The calculator (e.g. 'sum').

### 📍 Task 11: Calculate maximum and minimum subscriber counts from YouTube dataset.
*   **The Business Story:** We want to inspect the global boundaries of YouTube channel scales. What is the floor and what is the absolute ceiling?
*   **Syntax Blueprint:**
    Select the subscriber column from your loaded YouTube DataFrame and call `.max()` and `.min()` in separate cells or prints.

### 📍 Task 12: Find channel category having highest average views.
*   **The Business Story:** What genre of content captures the highest volume of consumer attention on average?
*   **Syntax Blueprint:**
    Group by the channel category column and calculate the average (`.mean()`) of the video views column. Sort the values descending to find the top performer!

---

## 🚀 Socratic Interview Prep (Answer in your Workbook!)

### Question 1:
*"If you try to run `df_superstore.groupby('Category')['Profit'].mean()` in Marimo and get a TypeError, what is the most likely root cause of the error?"*

### Question 2:
*"Why is it bad practice to do `df = df.groupby(...)` in a new Marimo cell, and what is the proper variable naming strategy to keep your notebook clean?"*
