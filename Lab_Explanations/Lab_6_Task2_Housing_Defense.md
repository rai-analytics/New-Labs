# Lab 6 Task 2: The Housing ETL Defense

You need to do this manually because the instructor is watching. Do not copy-paste a finished file. Type this out cell by cell in your notebook. 

Here is the exact code you need to type, followed by the **Polymath Defense**—the exact answers you need when the instructor tries to grill you on *why* you did it this way.

## What You Need to Type (The Execution)

**Cell 1: Load and Identify the Bleed**
```python
import pandas as pd

# Load the dataset
df = pd.read_csv('house_prices_train.csv')

# Find columns where more than 50% of the data is missing
threshold = 0.5
missing_pct = df.isnull().mean()
drop_cols = missing_pct[missing_pct > threshold].index.tolist()

print('Columns to drop:', drop_cols)
# Drop them permanently from this dataframe
df.drop(columns=drop_cols, inplace=True)
```

**Cell 2: The Imputation (Fixing the rest)**
```python
# Split the columns into numbers and text
num_cols = df.select_dtypes(include='number').columns
cat_cols = df.select_dtypes(include='object').columns

# Fix Numbers: Fill missing with MEDIAN
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fix Text: Fill missing with MODE (most frequent)
for col in cat_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)

print('Remaining nulls:', df.isnull().sum().sum())
print('Cleaned shape:', df.shape)
```

---

## 🦇 The Batman Defense (How to Answer the Instructor)

If he is following up, he is going to ask you "Why?" Don't answer like a student who just copied the lab manual. Answer like an Architect.

**Instructor's Trap #1:** *"Why did you use the MEDIAN for numeric columns instead of the MEAN (average)?"*
**Your Polymath Answer:** 
> "Because the Mean is easily corrupted by outliers. In a housing dataset, if you have 99 normal houses and 1 massive multi-million dollar mansion, the Mean gets dragged up artificially. If I fill missing values with the Mean, I'm overvaluing those empty rows. The Median finds the true middle of the market, ignoring the extreme outliers."

**Instructor's Trap #2:** *"Why did you drop columns with more than 50% missing data? Why not just use the median/mode to fill them too?"*
**Your Polymath Answer:** 
> "Because at 50% missing, I am no longer analyzing data; I am analyzing my own guesses. If I impute half a column, any machine learning model or analysis I run later will be heavily biased by my artificial inputs. It's an integrity issue. It's better to drop an unreliable feature entirely than to pollute the dataset with synthetic noise."

**Instructor's Trap #3:** *"What does `inplace=True` do?"*
**Your Polymath Answer:** 
> "It tells Pandas to modify the dataframe directly in memory, rather than creating a copy. It saves RAM, which is critical when performing ETL on large datasets."

---
Keep this open on your second screen. Type the code slowly. When he asks the follow-up, hit him with the logic. You've got this.
