import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.impute import KNNImputer

print("=========================================")
print("  LAB 10: EXECUTING ADVANCED DATA CLEANING")
print("=========================================\n")

# Part 1: Import and Explore
df = pd.read_csv(r'a:\Data Analytics 2_0\New Labs\Lab_10\Datasets\titanic_dirty.csv')
print(f"Loaded dirty dataset: {df.shape}")
print("Null counts before cleaning:")
print(df.isnull().sum())

# Part 2: Handle Missing Values
print("\n--- Part 2: Handling Nulls ---")
# Drop column with > 40% missing data
df = df.drop(columns=['Cabin'])

# Impute categorical ports with Mode
emb_mode = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(emb_mode)

# Advanced KNN Imputation for Age and Fare
numerical_cols = ['Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
imputer = KNNImputer(n_neighbors=5)
df[numerical_cols] = imputer.fit_transform(df[numerical_cols])

# Part 3: Handle Duplicates and Inconsistent Formatting
print("\n--- Part 3: Handling Duplicates & Casing ---")
# Deduplicate (subset checks true duplicates)
duplicate_mask = df.duplicated(subset=['Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])
df = df[~duplicate_mask].reset_index(drop=True)
print(f"Deduplicated dataset: {df.shape}")

# Standardize strings
df['Sex'] = df['Sex'].astype(str).str.strip().str.capitalize()
df['Embarked'] = df['Embarked'].astype(str).str.strip()

# Part 4: Handle Special Characters and Strings
print("\n--- Part 4: Regex Extraction & Punctuation Clean ---")
# Remove punctuation and special characters from Name
df['Name'] = df['Name'].str.replace(r'[^a-zA-Z0-9\s.,]', '', regex=True).str.strip()

# Extract Title using Regex
df['Title'] = df['Name'].str.extract(r',\s*([A-Za-z]+)\.', expand=False)
rare_titles = ['Dr', 'Rev', 'Noble']
df['Title'] = df['Title'].replace(rare_titles, 'Rare')
df['Title'] = df['Title'].fillna('Mr')

# Part 5: Validate Data and Outliers
print("\n--- Part 5: Outlier Cleaning & Schema Validation ---")
# Age IQR outlier removal
Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Enforce Age human ranges & outlier bounds
df = df[(df['Age'] >= 0) & (df['Age'] <= 100)]
df = df[(df['Age'] >= lower_bound) & (df['Age'] <= upper_bound)]

# Enforce non-negative transaction fares
df = df[df['Fare'] >= 0]

print(f"Final validated shape: {df.shape}")
print("Final null counts:")
print(df.isnull().sum())

# Pandera verification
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
    print("\nSTATUS: DATA IS CLEAN! Pandera schema checks passed successfully.")
except pa.errors.SchemaErrors as err:
    print("\nSCHEMA VALIDATION FAILED:")
    print(err)

# Part 6: Export Clean Data
df.to_csv(r'a:\Data Analytics 2_0\New Labs\Lab_10\Datasets\clean_titanic.csv', index=False)
print("\nCleaned dataset exported to Datasets/clean_titanic.csv successfully!")
