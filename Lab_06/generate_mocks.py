import pandas as pd
import numpy as np
import json

# Task 8: E-commerce Shipping (duplicates, datatypes)
df8 = pd.DataFrame({
    'ID': [1, 2, 2, 3],
    'Cost of the Product': ['250.50', '150.00', '150.00', '300.25'],
    'Customer rating': ['4', '5', '5', '3']
})
df8.to_csv('ecommerce_shipping.csv', index=False)

# Task 9: Amazon Reviews (string manip, word count)
df9 = pd.DataFrame({
    'Product_Name': ['Electronics - Apple iPad', 'Books - Data Science', 'Electronics - Sony TV'],
    'review_text': ['Great product, fast shipping! ' * 15, 'Okay book.', 'Amazing picture quality ' * 20]
})
df9.to_csv('amazon_reviews.csv', index=False)

# Task 10: Air Quality (datetime, resample)
dates = pd.date_range(start='2015-01-01', periods=100, freq='D')
df10 = pd.DataFrame({
    'Date': dates.tolist() * 3,
    'City': ['Delhi']*100 + ['Mumbai']*100 + ['Bangalore']*100,
    'AQI': np.random.randint(50, 400, size=300)
})
df10.to_csv('air_quality.csv', index=False)

# Task 11: Yelp JSON (flatten nested)
with open('yelp_businesses.json', 'w') as f:
    f.write('{"business_id": "1", "name": "Cafe A", "stars": 4.5, "attributes": {"WiFi": "free"}}\n')
    f.write('{"business_id": "2", "name": "Shop B", "stars": 3.0, "attributes": {"Parking": "yes"}}\n')

# Task 12: Student Performance (binning, encode, norm)
df12 = pd.DataFrame({
    'math score': [45, 65, 85, 95],
    'gender': ['male', 'female', 'female', 'male'],
    'race/ethnicity': ['group A', 'group B', 'group A', 'group C']
})
df12.to_csv('student_performance.csv', index=False)

# Task 13: Google Play Store (ETL function, clean strings)
df13 = pd.DataFrame({
    'App': ['App A', 'App B'],
    'Installs': ['10,000+', '500+'],
    'Price': ['$4.99', '0']
})
df13.to_csv('googleplaystore.csv', index=False)

# Task 14: Global Terrorism (EDA, aggregations)
df14 = pd.DataFrame({
    'country_txt': ['Iraq', 'Iraq', 'Afghanistan', 'Pakistan'],
    'iyear': [2010, 2010, 2011, 2011],
    'attacktype1_txt': ['Bombing', 'Armed Assault', 'Bombing', 'Assassination']
})
df14.to_csv('gtd_subset.csv', index=False)

# Task 15: US Accidents (Append, Merge, Pivot)
df15_2022 = pd.DataFrame({'ID': [1, 2], 'State': ['CA', 'TX'], 'Severity': [2, 3]})
df15_2022.to_csv('accidents_2022.csv', index=False)
df15_2023 = pd.DataFrame({'ID': [3, 4], 'State': ['CA', 'NY'], 'Severity': [4, 2]})
df15_2023.to_csv('accidents_2023.csv', index=False)
states_ref = pd.DataFrame({'Code': ['CA', 'TX', 'NY'], 'State_Name': ['California', 'Texas', 'New York']})
states_ref.to_csv('states_ref.csv', index=False)

print('All mock datasets generated successfully.')
