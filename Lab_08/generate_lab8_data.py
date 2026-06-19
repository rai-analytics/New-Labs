import pandas as pd
import numpy as np
import random
import string

num_rows = 2500

# Helper to generate random strings
def random_string(length=8):
    return ''.join(random.choices(string.ascii_letters, k=length))

# -------------------------------------------------------------------
# 1. Generate sales_data.csv (Tasks 1-10)
# -------------------------------------------------------------------
print("Generating sales_data.csv...")
cities = ['Lahore', 'Karachi', 'Islamabad', 'Faisalabad', 'Multan', 'Peshawar']
products = ['Laptop Pro', 'Wireless Mouse', 'Desk Chair', 'Mechanical Keyboard', 'Monitor 4K']
emails = ['user@domain.com', 'test@gmail.com', 'admin@company.org', 'invalid@@email..com', 'no_at_sign.com', 'good@valid.net']

data1 = {
    'Customer_Name': [f"  {random.choice(['Ali', 'Sara', 'John', 'Ahmed', 'Fatima'])} {random_string(4)}  " for _ in range(num_rows)],
    'City': [random.choice(cities) for _ in range(num_rows)],
    'Product_Name': [random.choice(products) for _ in range(num_rows)],
    'Sales': np.random.normal(loc=500, scale=100, size=num_rows),
    'Email': [random.choice(emails) for _ in range(num_rows)]
}

df_sales = pd.DataFrame(data1)

# Inject nulls in Sales (Task 1, 2, 3)
missing_idx = np.random.choice(num_rows, size=150, replace=False)
df_sales.loc[missing_idx, 'Sales'] = np.nan

# Inject specific outliers for IQR capping (Task 9)
outlier_idx = np.random.choice(num_rows, size=50, replace=False)
df_sales.loc[outlier_idx, 'Sales'] = 9999.99

# Inject text into numeric column to test Task 8
bad_num_idx = np.random.choice(num_rows, size=20, replace=False)
df_sales['Sales'] = df_sales['Sales'].astype(object)
df_sales.loc[bad_num_idx, 'Sales'] = 'Not a Number'

# Inconsistent City Casing (Task 6)
df_sales['City'] = df_sales['City'].apply(lambda x: x.lower() if random.random() > 0.5 else x.upper())

# Special characters in Product (Task 7)
df_sales['Product_Name'] = df_sales['Product_Name'].apply(lambda x: x + random.choice(['#', '$', '@!', '%']))

# Inject duplicates (Task 4)
df_sales = pd.concat([df_sales, df_sales.sample(n=100)], ignore_index=True)

df_sales.to_csv('Datasets/sales_data.csv', index=False)


# -------------------------------------------------------------------
# 2. Generate customers.csv (Task 16)
# -------------------------------------------------------------------
print("Generating customers.csv...")
data2 = {
    'Cust_ID': range(1, num_rows + 1),
    'Name': [random_string(6).lower() for _ in range(num_rows)], # inconsistent case
    'Contact': [f"03{random.randint(10,99)}-{random.randint(1000000,9999999)}" for _ in range(num_rows)],
    'Address': [f"{random_string(10)} st!#" for _ in range(num_rows)] # special chars
}
df_cust = pd.DataFrame(data2)

# Duplicates & Nulls
df_cust.loc[np.random.choice(num_rows, size=200, replace=False), 'Contact'] = np.nan
df_cust = pd.concat([df_cust, df_cust.sample(n=300)], ignore_index=True)

df_cust.to_csv('Datasets/customers.csv', index=False)


# -------------------------------------------------------------------
# 3. Generate employee_data.xlsx (Tasks 17-20)
# -------------------------------------------------------------------
print("Generating employee_data.xlsx...")
deps = ['Sales', 'HR', 'IT', 'Marketing', 'Finance']
data3 = {
    'Emp_Name': [f"  {random_string(5).lower()} {random_string(5).upper()}  " for _ in range(num_rows)],
    'Email': [random.choice(emails) for _ in range(num_rows)],
    'Phone': [f"0300{random.randint(111111,999999)}" if random.random() > 0.1 else "12345" for _ in range(num_rows)], # Invalid lengths
    'Age': np.random.randint(15, 75, size=num_rows), # Invalid ages <18 or >60
    'Department': [random.choice(deps) for _ in range(num_rows)],
    'Salary': np.random.normal(loc=60000, scale=15000, size=num_rows)
}
df_emp = pd.DataFrame(data3)

# Missing salaries for group-wise imputation (Task 18)
df_emp.loc[np.random.choice(num_rows, size=250, replace=False), 'Salary'] = np.nan

try:
    df_emp.to_excel('Datasets/employee_data.xlsx', index=False)
except ModuleNotFoundError:
    print("openpyxl not found. Please pip install openpyxl and rerun.")
    import sys; sys.exit(1)

print("Data Factory Execution Complete!")
