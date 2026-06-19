import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

print("========== TASK 8: E-Commerce Shipping (Remove Duplicates) ==========")
df8 = pd.read_csv('ecommerce_shipping.csv')
print("Duplicates before:", df8.duplicated().sum())
df8.drop_duplicates(inplace=True)
df8['Cost of the Product'] = pd.to_numeric(df8['Cost of the Product'])
df8['Customer rating'] = df8['Customer rating'].astype(int)
print("Duplicates after:", df8.duplicated().sum())
print(df8.dtypes)
print("-" * 50 + "\n")


print("========== TASK 9: Amazon Reviews (Feature Engineering) ==========")
df9 = pd.read_csv('amazon_reviews.csv')
# Extract category (assume format 'Category - Product')
df9['Category'] = df9['Product_Name'].str.split(' - ').str[0]
df9['review_length'] = df9['review_text'].str.split().str.len()
long_reviews = df9[df9['review_length'] > 50]
print(long_reviews[['Category', 'review_length']])
print("-" * 50 + "\n")


print("========== TASK 10: Air Quality (Resampling Time Series) ==========")
df10 = pd.read_csv('air_quality.csv')
df10['Date'] = pd.to_datetime(df10['Date'])
df10.set_index('Date', inplace=True)
monthly_aqi = df10.groupby('City').resample('ME')['AQI'].mean().unstack(level=0)
print(monthly_aqi.head())
# Plotting logic is here but we will not show plt.show() to prevent blocking
# monthly_aqi.plot()
# plt.title('Monthly AQI Trend')
print("-" * 50 + "\n")


print("========== TASK 11: Yelp JSON (Flattening Nested Data) ==========")
df11 = pd.read_json('yelp_businesses.json', lines=True)
# json_normalize flattens nested dictionaries
flattened_attrs = pd.json_normalize(df11['attributes'])
df11 = pd.concat([df11.drop(columns=['attributes']), flattened_attrs], axis=1)
high_rated = df11[df11['stars'] >= 4.0]
print(high_rated)
print("-" * 50 + "\n")


print("========== TASK 12: Student Performance (Binning & Encoding) ==========")
df12 = pd.read_csv('student_performance.csv')
df12['Grade'] = pd.cut(df12['math score'], bins=[0, 59, 69, 79, 89, 100], labels=['F', 'D', 'C', 'B', 'A'])
df12_encoded = pd.get_dummies(df12, columns=['gender', 'race/ethnicity'])
# Manual Min-Max Normalisation
col = 'math score'
df12_encoded[col] = (df12_encoded[col] - df12_encoded[col].min()) / (df12_encoded[col].max() - df12_encoded[col].min())
print(df12_encoded.head())
print("-" * 50 + "\n")


print("========== TASK 13: Google Play Store (ETL Pipeline Function) ==========")
def etl_pipeline(input_path, output_path):
    df = pd.read_csv(input_path)
    df['Installs'] = df['Installs'].str.replace(r'[+,]', '', regex=True).astype(int)
    df['Price'] = df['Price'].str.replace('$', '', regex=False).astype(float)
    df.to_csv(output_path, index=False)
    return df

clean_apps = etl_pipeline('googleplaystore.csv', 'clean_apps.csv')
print(clean_apps)
print("-" * 50 + "\n")


print("========== TASK 14: Global Terrorism (EDA Visualisations) ==========")
df14 = pd.read_csv('gtd_subset.csv')
print("Top Countries:\n", df14['country_txt'].value_counts().head(3))
print("Attacks per year:\n", df14.groupby('iyear').size())
# fig, axes = plt.subplots(1, 2, figsize=(10, 4)) # Skipped plot rendering
print("-" * 50 + "\n")


print("========== TASK 15: US Accidents (Append, Merge, Pivot) ==========")
df15_2022 = pd.read_csv('accidents_2022.csv')
df15_2023 = pd.read_csv('accidents_2023.csv')
states_ref = pd.read_csv('states_ref.csv')

# Append (Concat)
appended_df = pd.concat([df15_2022, df15_2023], ignore_index=True)
# Merge
merged_df = pd.merge(appended_df, states_ref, left_on='State', right_on='Code', how='left')
# Pivot
pivot_df = merged_df.pivot_table(index='State_Name', columns='Severity', values='ID', aggfunc='count', fill_value=0)
print(pivot_df)
print("-" * 50 + "\n")
