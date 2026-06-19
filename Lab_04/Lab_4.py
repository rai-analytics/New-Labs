import pandas as pd
import json
import os

print("========== TASK 1: Create Your Own Data ==========")
students = ['Ali', 'Sara', 'John', 'Ayesha']
marks = [88, 92, 79, 93]
print(students)
print(marks)
print("-" * 50 + "\n")

print("========== TASK 2: Read a Structured CSV File ==========")
# Loading dataset using pandas
data = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv')
print(data.head())
print("-" * 50 + "\n")

print("========== TASK 3: Identify Data Types ==========")
data.info()
print("\n")
print(data.describe())
print("-" * 50 + "\n")

print("========== TASK 4: Create Unstructured Data ==========")
feedback = ['Great service!', 'Average experience', 'Very poor quality']
for review in feedback:
    print(review)
print("-" * 50 + "\n")

print("========== TASK 5: Categorize a Mixed Dataset ==========")
data2 = {
    'Customer': ['Ali', 'Sara', 'John'],
    'Rating': [5, 3, 1],
    'Review': ['Excellent!', 'Okay', 'Bad']
}
df = pd.DataFrame(data2)
print(df)
print("-" * 50 + "\n")

print("========== TASK 6: Extract Metadata ==========")
print('Shape:', df.shape)
print('Column Names:', df.columns)
print('Data Types:\n', df.dtypes)
print("-" * 50 + "\n")

print("========== TASK 7: Working with Semi-Structured Data (JSON) ==========")
data_json = '{"student": "Ali", "age": 22, "courses": ["Math", "AI"]}'
parsed = json.loads(data_json)
print(parsed)
print("-" * 50 + "\n")

print("========== TASK 8: Explore Unstructured File Types ==========")
files_in_dir = os.listdir('.')
print("Files in current directory:", files_in_dir)
print("-" * 50 + "\n")

print("========== TASK 10: Mini Project - Data Categorization ==========")
# Combining everything using a mixed dataset (Employee Data)
project_data = {
    'Emp_ID': [101, 102, 103],
    'Department': ['Sales', 'HR', 'IT'],
    'Salary_PKR': [85000, 75000, 120000],
    'Performance_Review': ['Exceeded targets in Q1.', 'Needs improvement in teamwork.', 'Solid technical skills.']
}

project_df = pd.DataFrame(project_data)

print("--- Project Dataset ---")
print(project_df)

print("\n--- Metadata ---")
print("Shape:", project_df.shape)
print("Data Types:\n", project_df.dtypes)
print("-" * 50 + "\n")
