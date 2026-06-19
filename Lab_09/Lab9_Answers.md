# Lab 9: Python Data Cleaning & Validation Codebook
**Course:** Data Analytics  
**Focus:** 100% Programmatic Data Cleaning using Python (Pandas & NumPy)  
**Dataset:** `Datasets/titanic_dirty.csv` (1,550 rows of dirty passenger records)

This codebook contains exact, production-ready solutions for all 20 cleaning and validation tasks using Pandas. It is optimized for the latest Pandas standards (avoiding obsolete `inplace=True` warnings).

---

## Codebook Setup

To execute these solutions in your local environment or Google Colab, import the required libraries:

```python
import pandas as pd
import numpy as np
import re
```

---

## Solutions (Tasks 1-20)

### Task 1: Load the Dataset and Display Basic Info
**Goal:** Load the dirty Titanic dataset and output its structural properties.

```python
# Load the dirty dataset
df = pd.read_csv('Datasets/titanic_dirty.csv')

# Display first 5 records
print("--- First 5 Records ---")
print(df.head())

# Display dataset dimensions and types
print("\n--- Structural Info ---")
df.info()
```

---

### Task 2: Display Summary Statistics
**Goal:** Generate statistics for both numeric and categorical columns to spot initial issues (e.g., negative ages, negative fares).

```python
# Summary statistics including non-numeric columns
stats = df.describe(include='all')
print(stats)
```

---

### Task 3: Identify Missing Values
**Goal:** Count the exact number of null entries in every column.

```python
# Identify exact missing values
missing_counts = df.isnull().sum()
print("--- Missing Values Per Column ---")
print(missing_counts)
```

---

### Task 4: Handle Missing Values by Removing Rows
**Goal:** Remove rows where the `age` column is null.

```python
# Drop rows where 'age' is NaN
df_dropped_age = df.dropna(subset=['age'])
print(f"Original shape: {df.shape}")
print(f"Shape after dropping null ages: {df_dropped_age.shape}")
```

---

### Task 5: Impute Missing Numerical Values Using Mean
**Goal:** Replace all null values in the `age` column with the mean age.

```python
# Calculate age mean (excluding nulls)
age_mean = df['age'].mean()
print(f"Calculated Age Mean: {age_mean:.2f}")

# Fill nulls with calculated mean (safe assignment syntax)
df['age'] = df['age'].fillna(age_mean)

# Verify no nulls remain in 'age'
print(f"Remaining nulls in 'age': {df['age'].isnull().sum()}")
```

---

### Task 6: Impute Missing Categorical Values with Mode
**Goal:** Fill missing port values in the `embarked` column with the most common port (mode).

```python
# Find the most frequent port
embarked_mode = df['embarked'].mode()[0]
print(f"Most frequent port (Mode): '{embarked_mode}'")

# Fill nulls with mode
df['embarked'] = df['embarked'].fillna(embarked_mode)

# Verify
print(f"Remaining nulls in 'embarked': {df['embarked'].isnull().sum()}")
```

---

### Task 7: Detect and Remove Duplicates
**Goal:** Identify duplicate passenger rows and drop them.

```python
# Count duplicate rows
duplicate_count = df.duplicated().sum()
print(f"Duplicate rows identified: {duplicate_count}")

# Remove duplicates (safe assignment syntax)
df = df.drop_duplicates()
print(f"Shape after duplicate removal: {df.shape}")
```

---

### Task 8: Standardize Column Names
**Goal:** Clean column headers by stripping trailing whitespace and converting to lowercase.

```python
# Standardize column headers
df.columns = df.columns.str.strip().str.lower()
print("Standardized columns:", list(df.columns))
```

---

### Task 9: Remove Special Characters from a Text Column
**Goal:** Strip custom special characters (`@`, `#`) injected into the passenger description column (`who`).

```python
# Cast to string and apply regex cleaning (only allow alphanumeric characters and spaces)
df['who'] = df['who'].astype(str)
df['who'] = df['who'].str.replace(r'[^A-Za-z0-9 ]+', '', regex=True)

# Display sample of cleaned descriptions
print(df['who'].head())
```

---

### Task 10: Trim Extra Spaces from Strings
**Goal:** Remove leading/trailing whitespaces from the `embarked` text column to prevent matching issues.

```python
# Strip whitespace
df['embarked'] = df['embarked'].astype(str).str.strip()
print("Unique values in 'embarked' after trimming:", df['embarked'].unique())
```

---

### Task 11: Convert Inconsistent Capitalization
**Goal:** Convert gender inputs (`mAlE`, `FEMALE`, etc.) into standardized Title case.

```python
# Standardize gender casing
df['sex'] = df['sex'].astype(str).str.strip().str.capitalize()
print("Cleaned gender categories:", df['sex'].unique())
```

---

### Task 12: Convert Data Types Properly
**Goal:** Cast class designations (`pclass`) into categorical types to optimize memory footprint.

```python
# Cast to categorical data type
df['pclass'] = df['pclass'].astype('category')
print(df['pclass'].dtypes)
```

---

### Task 13: Identify and Fix Outliers Using IQR
**Goal:** Filter out severe outliers in the `age` column using the Interquartile Range (IQR) boundary.

```python
# Calculate boundaries
Q1 = df['age'].quantile(0.25)
Q3 = df['age'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"Age boundaries: {lower_bound:.2f} to {upper_bound:.2f}")

# Filter out outliers
df = df[(df['age'] >= lower_bound) & (df['age'] <= upper_bound)]
print(f"Shape after removing age outliers: {df.shape}")
```

---

### Task 14: Validate Numeric Data
**Goal:** Filter for invalid negative transactions in the `fare` column.

```python
# Identify invalid entries
invalid_fares = df[df['fare'] < 0]
print(f"Number of rows with negative fares: {len(invalid_fares)}")

# Clean negative fares by converting to NaN
df.loc[df['fare'] < 0, 'fare'] = np.nan
```

---

### Task 15: Validate Data Ranges
**Goal:** Identify invalid passenger ages outside the logical human window (0 to 100 years).

```python
# Query ages outside boundaries
invalid_ages = df[(df['age'] < 0) | (df['age'] > 100)]
print(f"Invalid passenger records found: {len(invalid_ages)}")

# Filter dataset to keep only logical ages
df = df[(df['age'] >= 0) & (df['age'] <= 100)]
```

---

### Task 16: Create a Function to Validate Data Consistency
**Goal:** Build a reusable, programmatic function to scan any dataframe for nulls, duplicates, and range anomalies.

```python
def validate_dataset(dataframe):
    print("=== Programmatic Validation Report ===")
    total_nulls = dataframe.isnull().sum().sum()
    total_dupes = dataframe.duplicated().sum()
    
    print(f"Total Null Values: {total_nulls}")
    print(f"Total Duplicate Rows: {total_dupes}")
    
    if 'age' in dataframe.columns:
        print(f"Age Range: {dataframe['age'].min():.1f} - {dataframe['age'].max():.1f}")
    if 'fare' in dataframe.columns:
        # Exclude nulls for min/max check
        print(f"Fare Range: {dataframe['fare'].min():.1f} - {dataframe['fare'].max():.1f}")
    
    if total_nulls == 0 and total_dupes == 0:
        print("Status: DATA IS CLEAN")
    else:
        print("Status: ISSUES DETECTED")

# Test validation function
validate_dataset(df)
```

---

### Task 17: Combine Data Cleaning Steps into a Reusable Function
**Goal:** Build a robust, single-call pipeline function to clean the raw DataFrame end-to-end.

```python
def clean_data(raw_data):
    # Copy DataFrame to avoid mutating the original
    data = raw_data.copy()
    
    # 1. Standardize column names
    data.columns = data.columns.str.strip().str.lower()
    
    # 2. Remove exact duplicates
    data = data.drop_duplicates()
    
    # 3. Impute missing numeric features (age)
    if 'age' in data.columns:
        data['age'] = data['age'].fillna(data['age'].mean())
        
    # 4. Impute missing categorical ports (embarked)
    if 'embarked' in data.columns:
        emb_mode = data['embarked'].mode()[0]
        data['embarked'] = data['embarked'].fillna(emb_mode)
        
    # 5. Standardize categorical features (sex)
    if 'sex' in data.columns:
        data['sex'] = data['sex'].astype(str).str.strip().str.capitalize()
        
    return data

# Test full pipeline function
df_test = pd.read_csv('Datasets/titanic_dirty.csv')
df_clean = clean_data(df_test)
print(f"End-to-End Pipeline Completed. Final Shape: {df_clean.shape}")
```

---

### Task 18: Export the Cleaned Dataset
**Goal:** Write the final clean DataFrame to a CSV file.

```python
# Export clean dataset
df_clean.to_csv('Datasets/cleaned_titanic.csv', index=False)
print("Clean dataset exported successfully!")
```

---

### Task 19: Challenge - Detect and Replace Outliers in 'fare' Column Using Mean
**Goal:** Clean the highly skewed `fare` column by capping outliers using the IQR technique and replacing them with the column mean.

```python
# 1. Calculate fare boundaries
Q1_fare = df_clean['fare'].quantile(0.25)
Q3_fare = df_clean['fare'].quantile(0.75)
IQR_fare = Q3_fare - Q1_fare

lower_fare = Q1_fare - 1.5 * IQR_fare
upper_fare = Q3_fare + 1.5 * IQR_fare

print(f"Logical Fare Boundaries: {lower_fare:.2f} to {upper_fare:.2f}")

# 2. Calculate fare mean for replacement
fare_mean = df_clean['fare'].mean()

# 3. Replace extreme outliers with mean
outlier_mask = (df_clean['fare'] < lower_fare) | (df_clean['fare'] > upper_fare)
print(f"Number of fare outliers capped: {outlier_mask.sum()}")

df_clean.loc[outlier_mask, 'fare'] = fare_mean
```

---

### Task 20: Challenge - Complete Validation Assertion Script
**Goal:** Write a production-level validation script that asserts zero nulls and zero duplicate rows, outputting `"Data is clean!"` if true.

```python
def final_assertion_check(dataframe):
    # Calculate nulls and duplicates
    nulls_remain = dataframe.isnull().sum().sum()
    dupes_remain = dataframe.duplicated().sum()
    
    # Assert conditions programmatically
    try:
        assert nulls_remain == 0, f"Assertion Failed: {nulls_remain} null values remain!"
        assert dupes_remain == 0, f"Assertion Failed: {dupes_remain} duplicate rows remain!"
        print("Data is clean! All assertions passed successfully.")
        return True
    except AssertionError as e:
        print(e)
        return False

# Run assertion on our clean data
final_assertion_check(df_clean)
```
