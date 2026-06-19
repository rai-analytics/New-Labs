Data Cleaning Lab for Data Analytics Students
This lab focuses on cleaning and validating data using Python (Pandas) and Excel. Students will handle NULL values, remove duplicates, trim spaces, correct formatting, and perform validation and imputation. The lab contains 20 tasks, with detailed solutions for the first 15 and the last 5 being comprehensive unsolved exercises.
Lab Topics
Data cleaning using Python (Pandas) and Excel
Handling NULLs / missing data
Removing duplicates
Handling special characters
Trimming spaces
Consistent formatting
Data validation
Data imputation
Lab Objective
Identify and clean common data quality issues.
Perform cleaning tasks in both Excel and Python.
Validate and prepare data for analysis.
Lab Tasks
Task 1: Identify Missing Values (Python)
Dataset: sales_data.csv
Instruction: Load the dataset and display total missing values per column.
import pandas as pd
df = pd.read_csv('sales_data.csv')
print(df.isnull().sum())
✅ Solution: Output will show the count of missing values in each column.
Task 2: Drop Rows with Missing Values (Python)
Remove rows with any missing value from the dataset.
clean_df = df.dropna()
✅ Solution: All rows with NULLs are dropped.
Task 3: Fill Missing Values with Mean (Python)
Fill missing values in the Sales column with its mean.
df['Sales'].fillna(df['Sales'].mean(), inplace=True)
✅ Solution: Missing sales values replaced by mean sales value.
Task 4: Identify and Remove Duplicates (Python)
Check for duplicates and remove them.
duplicates = df.duplicated().sum()
df.drop_duplicates(inplace=True)
✅ Solution: Duplicates identified and removed.
Task 5: Remove Extra Spaces (Python)
Trim spaces in Customer_Name column.
df['Customer_Name'] = df['Customer_Name'].str.strip()
✅ Solution: All leading and trailing spaces removed.
Task 6: Handle Inconsistent Case (Python)
Convert all City names to title case.
df['City'] = df['City'].str.title()
✅ Solution: Cities like 'lahore', 'LAHORE' → 'Lahore'.
Task 7: Remove Special Characters (Python)
Remove any special characters from Product_Name.
df['Product_Name'] = df['Product_Name'].str.replace('[^A-Za-z0-9 ]+', '', regex=True)
✅ Solution: Product names cleaned from unwanted symbols.
Task 8: Validate Data Type (Python)
Ensure Sales column is numeric.
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
✅ Solution: Non-numeric values converted to NaN.
Task 9: Replace Outliers with Median (Python)
Find and replace outliers in Sales using the interquartile range (IQR).
Q1 = df['Sales'].quantile(0.25)
Q3 = df['Sales'].quantile(0.75)
IQR = Q3 - Q1
df.loc[(df['Sales'] < Q1 - 1.5*IQR) | (df['Sales'] > Q3 + 1.5*IQR), 'Sales'] = df['Sales'].median()
✅ Solution: Outliers are capped at median value.
Task 10: Validate Email Addresses (Python)
Keep only valid email addresses in Email column.
import re
df = df[df['Email'].str.contains(r'^[\w\.-]+@[\w\.-]+\.\w+$', na=False)]
✅ Solution: Invalid email entries removed.
Task 11: Handle Missing Values in Excel
Open Excel sheet → Home → Find & Select → Go To Special → Blanks → Fill Down or use mean formula.
✅ Solution: Missing values filled.
Task 12: Remove Duplicates in Excel
Select data → Data tab → Remove Duplicates → Select Columns → OK.
✅ Solution: All duplicate rows removed.
Task 13: Trim Spaces in Excel
Use formula =TRIM(A2)
✅ Solution: Removes extra spaces in text entries.
Task 14: Fix Inconsistent Case in Excel
Use formula =PROPER(A2)
✅ Solution: Converts 'john DOE' → 'John Doe'.
Task 15: Validate Phone Numbers in Excel
Use formula =IF(LEN(A2)=10, 'Valid', 'Invalid')
✅ Solution: Invalid numbers identified.
Unsolved Comprehensive Tasks
Task 16: Combined Data Cleaning (Python)
Clean a dataset customers.csv having missing values, inconsistent cases, and duplicates. Write full Python code to:
- Drop duplicates
- Fill missing values
- Standardize case
- Remove special characters
Task 17: Validate and Clean Excel Data
Open employee_data.xlsx and:
- Trim names
- Format emails
- Validate phone numbers
- Highlight invalid entries using Conditional Formatting
Task 18: Impute Missing Values Intelligently
Write Python code to impute missing salaries using median by department (group-wise imputation).
Task 19: Data Validation in Python
Write Python code to:
- Ensure all ages are between 18 and 60
- Remove rows with invalid age values
- Report how many invalid rows were dropped.
Task 20: Full Data Cleaning Pipeline (Python + Excel)
Given a mixed-format dataset:
1. Load it in Python
2. Clean and validate data (all techniques above)
3. Export cleaned dataset to Excel
4. Use Excel formulas to verify no blanks or duplicates remain.