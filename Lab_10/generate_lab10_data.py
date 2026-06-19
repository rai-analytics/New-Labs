import pandas as pd
import numpy as np
import random

# Set random seed for reproducibility
np.random.seed(10)
random.seed(10)

# Generate 1200 rows of dirty passenger records
n = 1200

# Base passenger data
passenger_ids = np.arange(1, n + 1)
survived = np.random.choice([0, 1], size=n, p=[0.6, 0.4])
pclass = np.random.choice([1, 2, 3], size=n, p=[0.25, 0.25, 0.5])

# Names with titles and custom whitespaces/special characters
first_names = ["Owen", "Laina", "Florence", "William", "Elizabeth", "Marie", "John", "Alice", "George", "Anna", "Rev. Thomas", "Dr. Charles"]
last_names = ["Braund", "Heikkinen", "Cumings", "Allen", "Lurette", "Jussila", "McCarthy", "Andersson", "Vestrom", "Hewlett", "Dean", "Duff"]
titles = ["Mr.", "Miss.", "Mrs.", "Master.", "Dr.", "Rev.", "Noble."]

names = []
for _ in range(n):
    ln = random.choice(last_names)
    fn = random.choice(first_names)
    t = random.choice(titles)
    # Inject dirty formatting: extra spaces, trailing/leading tabs, special characters
    rand = random.random()
    if rand < 0.2:
        name = f"  {ln}, {t} {fn}  "
    elif rand < 0.4:
        name = f"{ln}, {t} {fn}!!**"
    elif rand < 0.6:
        name = f"{ln}, {t} {fn} $$"
    else:
        name = f"{ln}, {t} {fn}"
    names.append(name)

# Inconsistent genders
gender_pool = ['male', 'female', 'MALE', 'FEMALE', 'Male', 'Female', 'mAlE', 'fEmAlE']
sex = np.random.choice(gender_pool, size=n)

# Numeric features with missing data and outliers
age = np.random.normal(loc=29, scale=14, size=n)
# Inject negative ages, very large ages, and NaN values
age[np.random.choice(n, size=80, replace=False)] = np.nan
age[np.random.choice(n, size=15, replace=False)] = -15.0
age[np.random.choice(n, size=15, replace=False)] = 145.0

sibsp = np.random.choice([0, 1, 2, 3, 4], size=n, p=[0.7, 0.2, 0.05, 0.03, 0.02])
parch = np.random.choice([0, 1, 2, 3, 4], size=n, p=[0.75, 0.15, 0.05, 0.03, 0.02])

fare = np.random.exponential(scale=35, size=n)
# Inject negative fares, very large fares, and NaNs
fare[np.random.choice(n, size=50, replace=False)] = np.nan
fare[np.random.choice(n, size=10, replace=False)] = -50.0
fare[np.random.choice(n, size=10, replace=False)] = 6000.0

# Cabin column - more than 50% missing data (to test drop criteria > 40%)
cabins = []
cabin_pool = ['C85', 'C123', 'E46', 'G6', 'C103', 'D47', 'B30', 'A36']
for _ in range(n):
    if random.random() < 0.65: # 65% missing
        cabins.append(np.nan)
    else:
        cabins.append(random.choice(cabin_pool))

# Embarked column - categorical missing data
embarked_pool = ['S', 'C', 'Q', ' S ', 'C ', ' Q']
embarked = np.random.choice(embarked_pool, size=n)
embarked_null_indices = np.random.choice(n, size=40, replace=False)
embarked = embarked.astype(object)
embarked[embarked_null_indices] = np.nan

# Construct DataFrame
df = pd.DataFrame({
    'PassengerId': passenger_ids,
    'Survived': survived,
    'Pclass': pclass,
    'Name': names,
    'Sex': sex,
    'Age': age,
    'SibSp': sibsp,
    'Parch': parch,
    'Fare': fare,
    'Cabin': cabins,
    'Embarked': embarked
})

# Inject 30 duplicate records to test duplicate detection
duplicates = df.sample(n=30, random_state=42).copy()
# Tweak PassengerId for duplicates so they look like dirty inputs
duplicates['PassengerId'] = np.random.randint(1201, 2000, size=30)
df = pd.concat([df, duplicates], ignore_index=True)

# Export dirty dataset
df.to_csv(r'a:\Data Analytics 2_0\New Labs\Lab_10\Datasets\titanic_dirty.csv', index=False)
print("=== Lab 10 Dirty Titanic Dataset Generated Successfully! ===")
print(f"Shape: {df.shape}")
print(df.head(5))
print(f"Null percentages:\n{df.isnull().mean() * 100}%")
