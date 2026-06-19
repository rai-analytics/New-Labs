# Lab 10: Advanced Python Data Cleaning & Validation
**Course:** Data Analytics  
**Focus:** 100% Programmatic Data Cleaning, Advanced Imputation, Regex Extraction, & Schema Validation  
**Dataset:** `Datasets/titanic_dirty.csv` (1,230 rows of highly corrupted passenger records)

---

## 🛠️ Step 0: The Human Data Audit (The "Dirty Hands" Rule)
*Stop! Do not run any code yet.*

Before starting, open `Datasets/titanic_dirty.csv` in Excel or VS Code. Scroll down and manually inspect the following:
1. Look at the **Name** column. What special characters or extra spacing anomalies can you spot?
2. Look at the **Cabin** column. What is the frequency of empty cells compared to other columns?
3. Look at the **Age** and **Fare** columns. Do you see any negative values or absurd numbers?

> **Action Required:** Write down at least **3 business/data anomalies** you spotted with your eyes, and how they would ruin a standard machine learning model.

---

## 🧑‍💻 The Advanced Technical Architecture

In this lab, we don't just do simple `.fillna()`. We deploy:
*   **KNNImputer (K-Nearest Neighbors Imputer):** Instead of filling missing values with a flat mean (which ruins distribution), KNNImputer looks at the other features of a passenger (e.g., if class is 1st and fare is high, it finds passengers similar to them and uses their average age to fill the null!).
*   **Regex Group Extraction:** We use regular expressions to match and extract professional titles (`Mr.`, `Miss.`, `Mrs.`, etc.) from names to create a rich categorical feature.
*   **Automated Schema Assertion:** We check referential integrity and perform validation checks to ensure zero data pollution before saving.

---

## 🚀 Lab 10 Google Colab Executable Tasks

Below are the code blocks designed to be run sequentially in Google Colab. Copy them cell-by-cell and study the comments carefully.

### Cell 1: Environment Setup & Installs
```python
# Install advanced validation library (pandera) for the bonus challenge
!pip install pandera -q

import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.impute import KNNImputer

print("Setup completed successfully!")
```

---

### Part 1: Import and Explore

### Cell 2: Ingest the Raw Dataset
```python
# Load the dirty Titanic dataset
df = pd.read_csv('Datasets/titanic_dirty.csv')

# Display basic structural dimensions
print("--- Structural Shape ---")
print(df.shape)

# View data types and non-null counts
print("\n--- Structural Information ---")
df.info()
```

### Cell 3: Exploratory Data Profile
```python
# Generate summary statistics for numerical columns
print("--- Numerical Data Summary ---")
print(df.describe())

# Check unique values in categorical columns to identify casing errors
print("\n--- Unique Categories in 'Sex' ---")
print(df['Sex'].unique())

print("\n--- Unique Categories in 'Embarked' ---")
print(df['Embarked'].unique())
```

---

### Part 2: Handle Missing Values

### Cell 4: Calculate Null Percentages
```python
# List all columns with missing values and their percentage of missing data
null_percentages = (df.isnull().sum() / len(df)) * 100
print("--- Null Data Percentages ---")
print(null_percentages.sort_values(ascending=False))
```

### Cell 5: Advanced Column Drop & Mode Imputation
```python
# Task: Drop columns with > 40% missing data.
# Observation: Cabin has ~65% missing data. Dropping it prevents feeding garbage features to models.
df = df.drop(columns=['Cabin'])

# Task: Impute missing categorical ports (Embarked) using Mode
emb_mode = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(emb_mode)

print(f"Shape after dropping Cabin: {df.shape}")
print(f"Remaining nulls in Embarked: {df['Embarked'].isnull().sum()}")
```

### Cell 6: KNN Imputation for Missing Numerical Columns (Age & Fare)
*Why? KNNImputer calculates similarity based on class, sibling count, and parent count to impute missing ages/fares logically.*

```python
print("Nulls before KNN Imputation:")
print(df[['Age', 'Fare']].isnull().sum())

# Select numerical features for KNN similarity calculation
numerical_cols = ['Pclass', 'Age', 'SibSp', 'Parch', 'Fare']

# Initialize KNNImputer with 5 nearest neighbors
imputer = KNNImputer(n_neighbors=5)

# Fit and transform
df[numerical_cols] = imputer.fit_transform(df[numerical_cols])

print("\nNulls after KNN Imputation:")
print(df[['Age', 'Fare']].isnull().sum())
```

---

### Part 3: Handle Duplicates and Inconsistent Formatting

### Cell 7: Duplicate Detection & Removal
```python
# Count duplicate rows (excluding PassengerId to capture true business duplicates)
duplicate_mask = df.duplicated(subset=['Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])
print(f"Duplicates identified: {duplicate_mask.sum()}")

# Drop duplicate passenger rows
df = df[~duplicate_mask].reset_index(drop=True)
print(f"Final shape after duplicate removal: {df.shape}")
```

### Cell 8: Capitalization & Space Standardizing
```python
# Standardize gender inputs to Title case (Male, Female)
df['Sex'] = df['Sex'].astype(str).str.strip().str.capitalize()
print("Standardized Sex categories:", df['Sex'].unique())

# Strip spaces from ports
df['Embarked'] = df['Embarked'].astype(str).str.strip()
print("Standardized Embarked categories:", df['Embarked'].unique())
```

---

### Part 4: Handle Special Characters and Strings

### Cell 9: Regex String Cleaning
```python
# Standardize Name: Remove special punctuation characters (!, *, $) and trim extra whitespace
print("Sample names before regex clean:")
print(df['Name'].head(3))

# Regex: Allow only letters, numbers, spaces, dots, and commas
df['Name'] = df['Name'].str.replace(r'[^a-zA-Z0-9\s.,]', '', regex=True).str.strip()

print("\nSample names after regex clean:")
print(df['Name'].head(3))
```

### Cell 10: Extracting Passenger Titles
```# Extract 'Title' (Mr., Miss., Mrs., etc.) from the Name column using regex grouping
df['Title'] = df['Name'].str.extract(r',\s*([A-Za-z]+)\.', expand=False)

# View extracted titles count
print("--- Extracted Passenger Titles ---")
print(df['Title'].value_counts(dropna=False))

# Group rare or undefined titles into 'Rare' category
rare_titles = ['Dr', 'Rev', 'Noble']
df['Title'] = df['Title'].replace(rare_titles, 'Rare')
df['Title'] = df['Title'].fillna('Mr') # default mode for undefined

print("\n--- Final Consolidated Titles ---")
print(df['Title'].value_counts())
```

---

### Part 5: Validate Data and Outliers

### Cell 11: Range Checks & Logical Validation
```python
# Detect and remove out-of-bounds outliers using IQR method for 'Age'
Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Enforce logical human bounds (Age must be between 0 and 100)
df = df[(df['Age'] >= 0) & (df['Age'] <= 100)]
df = df[(df['Age'] >= lower_bound) & (df['Age'] <= upper_bound)]

# Enforce positive transaction values in 'Fare'
df = df[df['Fare'] >= 0]

print(f"Shape after filtering out-of-range records & outliers: {df.shape}")
```

### Cell 12: Automated Schema Assertion (Bonus Challenge using Pandera)
```python
import pandera as pa

# Define programmatic data schema constraints
schema = pa.DataFrameSchema({
    "Survived": pa.Column(int, checks=pa.Check.isin([0, 1])),
    "Pclass": pa.Column(float, checks=pa.Check.isin([1.0, 2.0, 3.0])),
    "Sex": pa.Column(str, checks=pa.Check.isin(["Male", "Female"])),
    "Age": pa.Column(float, checks=pa.Check.in_range(0, 100)),
    "Fare": pa.Column(float, checks=pa.Check.greater_than_or_equal_to(0)),
    "Embarked": pa.Column(str, checks=pa.Check.isin(["S", "C", "Q"]))
})

# Run schema validation assertion
try:
    schema.validate(df, lazy=True)
    print("STATUS: DATA IS CLEAN! Automated Pandera schema checks passed perfectly.")
except pa.errors.SchemaErrors as err:
    print("SCHEMA VALIDATION FAILED:")
    print(err)
```

---

### Part 6: Save and Visualize

### Cell 13: Export Clean Dataset
```python
# Save clean dataset
df.to_csv('Datasets/clean_titanic.csv', index=False)
print("Saved clean records to Datasets/clean_titanic.csv")
```

### Cell 14: Visualize Before vs. After Cleaning comparisons
```python
# Create a figure comparing original vs cleaned features
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Original dirty data shape heatmap
dirty_df = pd.read_csv('Datasets/titanic_dirty.csv')
sns.heatmap(dirty_df.isnull(), cbar=False, cmap='viridis', ax=axes[0])
axes[0].set_title('Original Dirty Dataset (Yellow lines show Nulls)')

# Cleaned data shape heatmap
sns.heatmap(df.isnull(), cbar=False, cmap='viridis', ax=axes[1])
axes[1].set_title('Final Cleaned Dataset')

plt.tight_layout()
plt.show()
```
