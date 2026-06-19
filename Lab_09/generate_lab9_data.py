import pandas as pd
import numpy as np
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate 1500 rows of synthetic dirty Titanic data
num_rows = 1500

# Base data pools
sex_pool = ['male', 'female', 'MALE', 'FEMALE', 'mAlE', 'fEmAlE']
embarked_pool = ['S', 'C', 'Q', ' S ', ' C', 'Q  ', None]
who_pool = ['man', 'woman', 'child']
class_pool = [1, 2, 3]

# Generate arrays
pclass = np.random.choice(class_pool, size=num_rows, p=[0.24, 0.21, 0.55])
sex = np.random.choice(sex_pool, size=num_rows)
age = np.random.normal(loc=28, scale=14, size=num_rows) # Will have negative ages to clean
sibsp = np.random.randint(0, 5, size=num_rows)
parch = np.random.randint(0, 4, size=num_rows)
fare = np.random.exponential(scale=32, size=num_rows) # Skewed fare
embarked = np.random.choice(embarked_pool, size=num_rows)
who = np.random.choice(who_pool, size=num_rows)

# Inject dirty elements
# 1. Null values
age[np.random.choice(num_rows, size=150, replace=False)] = np.nan
fare[np.random.choice(num_rows, size=50, replace=False)] = np.nan

# 2. Extreme Outliers
# Negative age and super old age
age[np.random.choice(num_rows, size=10, replace=False)] = -5.0
age[np.random.choice(num_rows, size=10, replace=False)] = 150.0

# Negative fare and massive fare
fare[np.random.choice(num_rows, size=10, replace=False)] = -25.0
fare[np.random.choice(num_rows, size=10, replace=False)] = 4500.0

# Create DataFrame
df = pd.DataFrame({
    'pclass': pclass,
    'sex': sex,
    'age': age,
    'sibsp': sibsp,
    'parch': parch,
    'fare': fare,
    'embarked': embarked,
    'who': who
})

# Add special characters to 'who' for the cleaning task
df['who'] = df['who'].apply(lambda x: f" {x} @# " if random.random() < 0.3 else x)

# Add exact duplicates
duplicates = df.sample(n=50, random_state=42).copy()
df = pd.concat([df, duplicates], ignore_index=True)

# Shuffle
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Export
df.to_csv(r'a:\Data Analytics 2_0\New Labs\Lab_9\Datasets\titanic_dirty.csv', index=False)
print("=== Dataset Generated ===")
print(f"Shape: {df.shape}")
print(df.head(5))
print(f"Nulls:\n{df.isnull().sum()}")
