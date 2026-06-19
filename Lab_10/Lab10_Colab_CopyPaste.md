# Lab 10 Google Colab Copy-Paste Notebook Blueprint

This document contains pre-formatted text and code blocks. Keep this file open in split screen while building your Google Colab notebook!

---

### [Colab Cell 1: TEXT]
```markdown
# Lab 10: Advanced Data Cleaning and Validation
**Student:** Rai Analytics  
**Focus:** Advanced Imputation, Regex Title Extraction, and Pandera Schema Validation
```

---

### [Colab Cell 2: CODE]
```python
# 1. Install Pandera validation library
!pip install pandera scikit-learn -q

# 2. Import standard data stack
import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.impute import KNNImputer

print("Environment setup complete! All advanced libraries loaded.")
```

---

### [Colab Cell 3: TEXT]
```markdown
## Part 1: Import and Explore
In this section, we ingest the dirty dataset and perform structural profiling.
```

---

### [Colab Cell 4: CODE]
```python
# Load the raw dirty dataset
df = pd.read_csv('Datasets/titanic_dirty.csv')

# Display basic structural dimensions
print("--- Dataset Shape ---")
print(df.shape)

# View data types and non-null counts
print("\n--- Structural Information ---")
df.info()

# Summary statistics for numerical columns
print("\n--- Numerical Data Summary ---")
print(df.describe())

# Check unique values in categorical columns to identify casing errors
print("\n--- Unique Categories in 'Sex' ---")
print(df['Sex'].unique())

print("\n--- Unique Categories in 'Embarked' ---")
print(df['Embarked'].unique())
```

---

### [Colab Cell 5: TEXT]
```markdown
## Part 2: Handle Missing Values
We calculate missing data percentages, drop high-null columns (>40%), and run advanced KNN Imputation for Age and Fare.
```

---

### [Colab Cell 6: CODE]
```python
# 1. Calculate missing value percentages
null_percentages = (df.isnull().sum() / len(df)) * 100
print("--- Initial Null Percentages ---")
print(null_percentages.sort_values(ascending=False))

# 2. Drop columns with > 40% missing data (Cabin has 65% nulls)
df = df.drop(columns=['Cabin'])

# 3. Impute missing categorical ports (Embarked) using Mode
emb_mode = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(emb_mode)

# 4. Perform Advanced KNN Imputation for Age & Fare (n_neighbors=5)
print("\nNull counts before KNN Imputation:")
print(df[['Age', 'Fare']].isnull().sum())

numerical_cols = ['Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
imputer = KNNImputer(n_neighbors=5)
df[numerical_cols] = imputer.fit_transform(df[numerical_cols])

print("\nNull counts after KNN Imputation:")
print(df[['Age', 'Fare']].isnull().sum())
```

---

### [Colab Cell 7: TEXT]
```markdown
## Part 3: Handle Duplicates and Inconsistent Formatting
Here we isolate exact duplicates and standardize inconsistent string capitalization.
```

---

### [Colab Cell 8: CODE]
```python
# 1. Detect and count duplicate passenger rows (excluding PassengerId)
duplicate_mask = df.duplicated(subset=['Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])
print(f"Total duplicate rows identified: {duplicate_mask.sum()}")

# 2. Drop duplicates and reset index
df = df[~duplicate_mask].reset_index(drop=True)
print(f"Dataset shape after duplicate removal: {df.shape}")

# 3. Standardize capitalization and strip extra spacing
df['Sex'] = df['Sex'].astype(str).str.strip().str.capitalize()
df['Embarked'] = df['Embarked'].astype(str).str.strip()

print("\nCleaned unique Sex categories:", df['Sex'].unique())
print("Cleaned unique Embarked categories:", df['Embarked'].unique())
```

---

### [Colab Cell 9: TEXT]
```markdown
## Part 4: Handle Special Characters and Strings
We clean special characters from names using regex and extract passenger professional titles.
```

---

### [Colab Cell 10: CODE]
```python
# 1. Strip custom special punctuation symbols (!, *, $) from Name
df['Name'] = df['Name'].str.replace(r'[^a-zA-Z0-9\s.,]', '', regex=True).str.strip()

# 2. Extract Title from Name using regular expressions
df['Title'] = df['Name'].str.extract(r',\s*([A-Za-z]+)\.', expand=False)

# 3. Group rare professional titles to avoid sparse category issues
rare_titles = ['Dr', 'Rev', 'Noble']
df['Title'] = df['Title'].replace(rare_titles, 'Rare')
df['Title'] = df['Title'].fillna('Mr')

print("--- Extracted and Consolidated Passenger Titles ---")
print(df['Title'].value_counts())
```

---

### [Colab Cell 11: TEXT]
```markdown
## Part 5: Validate Data and Outliers
We remove numerical outliers using the IQR boundary rule, enforce value ranges, and run automated schema validation checks.
```

---

### [Colab Cell 12: CODE]
```python
# 1. Filter out extreme Age outliers using the Interquartile Range (IQR) method
Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df = df[(df['Age'] >= 0) & (df['Age'] <= 100)]
df = df[(df['Age'] >= lower_bound) & (df['Age'] <= upper_bound)]

# 2. Enforce logical bounds (Fares must be non-negative)
df = df[df['Fare'] >= 0]
print(f"Shape after outlier & range validations: {df.shape}")

# 3. Programmatic schema checks using Pandera
import pandera as pa
schema = pa.DataFrameSchema({
    "Survived": pa.Column(int, checks=pa.Check.isin([0, 1])),
    "Pclass": pa.Column(float, checks=pa.Check.isin([1.0, 2.0, 3.0])),
    "Sex": pa.Column(str, checks=pa.Check.isin(["Male", "Female"])),
    "Age": pa.Column(float, checks=pa.Check.in_range(0, 100)),
    "Fare": pa.Column(float, checks=pa.Check.greater_than_or_equal_to(0)),
    "Embarked": pa.Column(str, checks=pa.Check.isin(["S", "C", "Q"]))
})

try:
    schema.validate(df, lazy=True)
    print("\nSTATUS: DATA IS CLEAN! Automated schema checks passed perfectly.")
except pa.errors.SchemaErrors as err:
    print("\nSCHEMA VALIDATION FAILED:")
    print(err)
```

---

### [Colab Cell 13: TEXT]
```markdown
## Part 6: Save and Visualize Data
In this final section, we save our cleaned, validated records and plot before-and-after heatmaps.
```

---

### [Colab Cell 14: CODE]
```python
# 1. Export cleaned dataset to CSV
df.to_csv('Datasets/clean_titanic.csv', index=False)
print("Saved cleaned records to Datasets/clean_titanic.csv successfully!")

# 2. Visualize missing values before vs. after cleaning
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Load original raw data to draw comparison heatmap
dirty_df = pd.read_csv('Datasets/titanic_dirty.csv')
sns.heatmap(dirty_df.isnull(), cbar=False, cmap='viridis', ax=axes[0])
axes[0].set_title('Original Dirty Dataset (Yellow shows Nulls)')

# Cleaned data heatmap
sns.heatmap(df.isnull(), cbar=False, cmap='viridis', ax=axes[1])
axes[1].set_title('Final Cleaned Dataset (No Nulls)')

plt.tight_layout()
plt.show()
```
