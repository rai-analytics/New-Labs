# Lab 11 Google Colab Copy-Paste Notebook Blueprint

This document contains pre-formatted text and code blocks for Google Colab. Keep this file open in split screen while building your Colab notebook!

---

### [Colab Cell 1: TEXT]
```markdown
# Lab 11: Organizing and Manipulating Data using Python
**Student:** Rai Analytics  
**Course:** Data Analytics 2.0  
**Focus:** Advanced Indexing, Slicing, Sorting, Concatenation, Reshaping, and NumPy Array Challenge
```

---

### [Colab Cell 2: CODE]
```python
# 1. Import the analytical data stack
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual preferences for high-quality graphs
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

print("Environment setup complete! All advanced libraries loaded and ready.")
```

---

### [Colab Cell 3: TEXT]
```markdown
## Part 1: Import and Explore Data
In this section, we load the dataset and perform an initial structural profile of the variables, data types, and shape.
```

---

### [Colab Cell 4: CODE]
```python
# Load Seaborn's built-in Titanic dataset (Option 2 - most robust for Google Colab)
df = sns.load_dataset('titanic')

print("--- Dataset Shape ---")
print(df.shape)

print("\n--- Structural Information ---")
df.info()

print("\n--- Numerical Data Summary ---")
display(df.describe())

print("\n--- Head (First 5 records) ---")
display(df.head())

print("\n--- Tail (Last 5 records) ---")
display(df.tail())
```

---

### [Colab Cell 5: TEXT]
```markdown
## Part 2: Sorting Data
Sorting allows us to reorder records to spot patterns (e.g., youngest/oldest passengers, highest spenders, or patterns based on gender and age).
```

---

### [Colab Cell 6: CODE]
```python
# 1. Sort dataset by age (ascending)
df_sorted_age = df.sort_values(by='age', ascending=True)
print("--- Sorted by Age (Ascending) ---")
display(df_sorted_age[['sex', 'age', 'class', 'fare']].head(10))

# 2. Sort by fare (descending)
df_sorted_fare = df.sort_values(by='fare', ascending=False)
print("\n--- Sorted by Fare (Descending) ---")
display(df_sorted_fare[['sex', 'age', 'class', 'fare']].head(10))

# 3. Multi-key sorting: sex (alphabetical) and age (ascending)
df_multi_sorted = df.sort_values(by=['sex', 'age'], ascending=[True, True])
print("\n--- Multi-Key Sorted by Sex and Age ---")
display(df_multi_sorted[['sex', 'age', 'class', 'fare']].head(10))
```

---

### [Colab Cell 7: TEXT]
```markdown
## Part 3: Filtering Data
Filtering lets us narrow down our focus to specific sub-cohorts of interest, such as high-value female survivors or male passengers in First Class.
```

---

### [Colab Cell 8: CODE]
```python
# 1. Filter passengers who are female and survived
female_survived = df[(df['sex'] == 'female') & (df['survived'] == 1)]
print(f"Total Female Survivors: {len(female_survived)}")
display(female_survived[['sex', 'age', 'class', 'survived']].head())

# 2. Filter passengers with fare > 50
high_fare_passengers = df[df['fare'] > 50]
print(f"\nPassengers with Fare > $50: {len(high_fare_passengers)}")
display(high_fare_passengers[['sex', 'age', 'class', 'fare']].head())

# 3. Filter passengers between ages 20 and 40 (inclusive)
age_bracket = df[(df['age'] >= 20) & (df['age'] <= 40)]
print(f"\nPassengers between ages 20 and 40: {len(age_bracket)}")
display(age_bracket[['sex', 'age', 'class']].head())

# 4. Use query() to find male passengers from Class 1 (pclass == 1)
# Note: Seaborn's dataset contains the integer column 'pclass'
male_class1_query = df.query("sex == 'male' and pclass == 1")
print(f"\nQuery Result: Male Passengers in Class 1: {len(male_class1_query)}")
display(male_class1_query[['sex', 'pclass', 'age', 'fare']].head())
```

---

### [Colab Cell 9: TEXT]
```markdown
## Part 4: Slicing and Indexing
Here, we practice selecting columns, using index-based slicing (`iloc`), label-based slicing (`loc`), and resetting indexes.
```

---

### [Colab Cell 10: CODE]
```python
# 1. Select specific columns
selected_columns = df[['survived', 'pclass', 'sex', 'age', 'fare']]
print("--- Selected Key Columns ---")
display(selected_columns.head())

# 2. Display first 10 rows with iloc (integer location slicing)
iloc_10 = df.iloc[:10]
print("\n--- First 10 Rows using iloc ---")
display(iloc_10)

# 3. Display selected rows and columns with loc (label-based indexing)
# Slicing index 10 to 20 for 'survived', 'sex', 'age', and 'class' columns
loc_slice = df.loc[10:20, ['survived', 'sex', 'age', 'class']]
print("\n--- Custom slice using loc (Rows 10-20) ---")
display(loc_slice)

# 4. Change index to 'embark_town' and reset index
df_indexed = df.set_index('embark_town')
print("\n--- Head with 'embark_town' set as index ---")
display(df_indexed.head(3))

# Reset back to default integer index
df_reset = df_indexed.reset_index()
print("\n--- Head after resetting the index back to integer ---")
display(df_reset.head(3))
```

---

### [Colab Cell 11: TEXT]
```markdown
## Part 5: Appending and Concatenating
We merge subsets together. 
*Note on Modern Pandas:* The `.append()` method was deprecated in version 1.4.0 and completely removed in 2.0.0. To avoid `AttributeError: 'DataFrame' object has no attribute 'append'`, we use `pd.concat()` which is the modern standard.
```

---

### [Colab Cell 12: CODE]
```python
# 1. Create a dummy dataset of 2 new passengers
dummy_data = {
    'survived': [0, 1],
    'pclass': [3, 1],
    'sex': ['male', 'female'],
    'age': [22.0, 36.0],
    'sibsp': [0, 1],
    'parch': [0, 0],
    'fare': [7.25, 71.2833],
    'embarked': ['S', 'C'],
    'class': ['Third', 'First'],
    'who': ['man', 'woman'],
    'adult_male': [True, False],
    'deck': [None, 'C'],
    'embark_town': ['Southampton', 'Cherbourg'],
    'alive': ['no', 'yes'],
    'alone': [True, False]
}
dummy_df = pd.DataFrame(dummy_data)
print("--- Dummy Passengers DataFrame ---")
display(dummy_df)

# Append dummy to original using pd.concat (Modern, warning-free approach)
df_appended = pd.concat([df, dummy_df], ignore_index=True)
print(f"\nAppended dataset shape: Original {df.shape} -> New {df_appended.shape}")

# 2. Concatenate male and female subsets
male_subset = df[df['sex'] == 'male']
female_subset = df[df['sex'] == 'female']
print(f"\nSubsets - Male rows: {len(male_subset)}, Female rows: {len(female_subset)}")

df_concat_gender = pd.concat([male_subset, female_subset], ignore_index=True)
print(f"Concatenated gender subsets shape: {df_concat_gender.shape}")
```

---

### [Colab Cell 13: TEXT]
```markdown
## Part 6: Transposing and Reshaping
Reshaping dataframes enables multi-dimensional views. We transpose a subset, create a pivot table calculating average fares, and unpivot it back using `melt()`.
```

---

### [Colab Cell 14: CODE]
```python
# 1. Transpose first 5 rows
transposed_subset = df.head(5).T
print("--- Transposed First 5 Rows ---")
display(transposed_subset)

# 2. Create a Pivot Table (Average Fare by Class and Gender)
pivot_fare = df.pivot_table(
    index='pclass', 
    columns='sex', 
    values='fare', 
    aggfunc='mean'
)
print("\n--- Pivot Table: Avg Fare by Pclass & Sex ---")
display(pivot_fare)

# 3. Unpivot the pivot table using melt()
# Reset the index of the pivot table to make 'pclass' a column
pivot_reset = pivot_fare.reset_index()
melted_df = pd.melt(
    pivot_reset, 
    id_vars=['pclass'], 
    value_vars=['female', 'male'],
    var_name='gender', 
    value_name='avg_fare'
)
print("\n--- Melted (Unpivoted) DataFrame ---")
display(melted_df)
```

---

### [Colab Cell 15: TEXT]
```markdown
## Part 7: Truncating and Dropping
Here, we drop unnecessary columns, remove rows with missing values in critical columns like `age`, and truncate records based on age bounds.
```

---

### [Colab Cell 16: CODE]
```python
# 1. Drop specific columns ('deck' and 'embark_town')
df_dropped = df.drop(columns=['deck', 'embark_town'])
print(f"Columns remaining after drop: {df_dropped.columns.tolist()[:8]}")

# 2. Drop rows with missing values in 'age'
# To avoid modern pandas Copy-on-Write warnings, we use explicit .copy()
df_no_missing_age = df.dropna(subset=['age']).copy()
print(f"Rows before dropping missing ages: {len(df)}")
print(f"Rows after dropping missing ages: {len(df_no_missing_age)}")

# 3. Truncate dataset for ages between 18 and 40 (inclusive)
df_truncated = df[(df['age'] >= 18) & (df['age'] <= 40)].reset_index(drop=True)
print(f"Truncated dataset shape (Ages 18-40): {df_truncated.shape}")
display(df_truncated.head())
```

---

### [Colab Cell 17: TEXT]
```markdown
## Part 8: Data Validation and Visualization
We perform integrity checks for null values and plot graphical representations of passenger ages and survival rates by class and gender.
```

---

### [Colab Cell 18: CODE]
```python
# 1. Check for null values across the entire dataset
print("--- Missing Values Count per Column ---")
print(df.isnull().sum())

# 2. Visualizations
fig, axes = plt.subplots(1, 2, figsize=(16, 5))

# Plot 1: Histogram of Age Distribution
sns.histplot(
    df['age'].dropna(), 
    bins=25, 
    kde=True, 
    color='royalblue', 
    ax=axes[0]
)
axes[0].set_title('Passenger Age Distribution')
axes[0].set_xlabel('Age')
axes[0].set_ylabel('Frequency')

# Plot 2: Bar Chart showing survival rates by passenger class and gender
sns.barplot(
    data=df, 
    x='pclass', 
    y='survived', 
    hue='sex', 
    palette='muted', 
    errorbar=None, 
    ax=axes[1]
)
axes[1].set_title('Survival Rate by Passenger Class and Sex')
axes[1].set_xlabel('Passenger Class (Pclass)')
axes[1].set_ylabel('Survival Rate (Mean)')

plt.tight_layout()
plt.show()
```

---

### [Colab Cell 19: TEXT]
```markdown
## Part 9: Save Organized Data
We save our final, cleanly organized and filtered subset (excluding rows with missing ages) as a CSV file.
```

---

### [Colab Cell 20: CODE]
```python
# Save organized dataset (excluding missing ages) to CSV
# Using 'index=False' prevents Pandas from creating an extra column for index numbers
output_path = 'titanic_cleaned.csv'
df_no_missing_age.to_csv(output_path, index=False)

print("STATUS: SUCCESS! Cleaned dataset exported.")
print(f"Final shape of the saved file: {df_no_missing_age.shape}")
```

---

### [Colab Cell 21: TEXT]
```markdown
## Challenge (Bonus Section): NumPy Array Manipulation
We convert selected numeric columns to raw NumPy arrays, and manually apply sorting and filtering algorithms to calculate descriptive statistics.
```

---

### [Colab Cell 22: CODE]
```python
# 1. Convert 'age' and 'fare' columns into NumPy arrays
# We drop NaNs from age to allow mathematical array calculations
age_array = df['age'].dropna().to_numpy()
fare_array = df['fare'].to_numpy()

print(f"Age Array Type: {type(age_array)}, Size: {age_array.size}")
print(f"Fare Array Type: {type(fare_array)}, Size: {fare_array.size}")

# 2. Sort and filter these arrays manually
# Sort ages in ascending order
sorted_ages_np = np.sort(age_array)

# Filter fares greater than 50
filtered_fares_np = fare_array[fare_array > 50]

# 3. Print descriptive statistics using NumPy functions
print("\n--- Age Array Manual Statistics (Sorted) ---")
print(f"Youngest Age: {np.min(sorted_ages_np)}")
print(f"Oldest Age:   {np.max(sorted_ages_np)}")
print(f"Average Age:  {np.mean(sorted_ages_np):.2f}")

print("\n--- Fare Array Manual Statistics (Filtered > 50) ---")
print(f"Minimum Fare: {np.min(fare_array):.2f}")
print(f"Maximum Fare: {np.max(fare_array):.2f}")
print(f"Average Fare: {np.mean(fare_array):.2f}")
print(f"Total Fares > $50 Count: {filtered_fares_np.size}")
print(f"Sum of High Fares:       ${np.sum(filtered_fares_np):,.2f}")
```
