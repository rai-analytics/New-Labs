import pandas as pd
from datetime import datetime
import json

print("========== TASK 1: Understanding Data Science ==========")
print('Data Science combines statistics, programming, and domain expertise to extract insights from data.')
print("-" * 50 + "\n")


print("========== TASK 2: Working with Variable Types ==========")
student_name = "Ali"             # String
student_age = 24                 # Numeric (int)
is_enrolled = True               # Boolean
join_date = datetime.now()       # Datetime

print(f"Name type: {type(student_name)}")
print(f"Age type: {type(student_age)}")
print(f"Enrolled type: {type(is_enrolled)}")
print(f"Date type: {type(join_date)}")
print("-" * 50 + "\n")


print("========== TASK 3: Understanding Data Structures ==========")
names_list = ["Ali", "Sara", "John"]
marks_tuple = (85, 90, 78)

combined_data = {
    "Name": names_list,
    "Marks": marks_tuple
}

df_marks = pd.DataFrame(combined_data)
print(df_marks)
print("-" * 50 + "\n")


print("========== TASK 4: Tables, Rows, and Columns ==========")
data = {
    "Name": ["Ali", "Sara", "John"],
    "Age": [24, 22, 25],
    "City": ["Lahore", "Karachi", "Islamabad"]
}
df_students = pd.DataFrame(data)

# Adding a new column
df_students["Gender"] = ["Male", "Female", "Male"]
print(df_students)
print("-" * 50 + "\n")


print("========== TASK 5: Categorizing Data ==========")
# Exploring qualitative vs quantitative
print("Dataset created in Task 4.")
print(df_students)
print("-" * 50 + "\n")


print("========== TASK 6: Structured and Unstructured Data ==========")
structured_data = pd.DataFrame({'ID': [1, 2], 'Sales': [1000, 1500]})
unstructured_text = ["Customer was very happy.", "Delivery was delayed."]

print("Structured:")
print(structured_data)
print("\nUnstructured:")
for text in unstructured_text:
    print(text)
print("-" * 50 + "\n")


print("========== TASK 7: Metadata ==========")
print("Shape:", df_students.shape)
print("Columns:", df_students.columns)
print("Data Types:\n", df_students.dtypes)
print("-" * 50 + "\n")


print("========== TASK 9: Mini Integration Project ==========")
project_data = {
    "Name": ["Ali", "Sara", "John", "Ayesha", "Bilal"],
    "Age": [22, 24, 23, 21, 25],
    "Passed": [True, True, False, True, False],
    "Enrollment_Date": [datetime(2023, 9, 1), datetime(2023, 9, 2), datetime(2023, 9, 3), datetime(2023, 9, 4), datetime(2023, 9, 5)],
    "Feedback": ["Excellent work", "Good participation", "Needs improvement", "Outstanding", "Missed classes"]
}

df_project = pd.DataFrame(project_data)

print("--- The Dataset ---")
print(df_project)

print("\n--- Metadata & Structure Summary ---")
print("Shape (Rows, Columns):", df_project.shape)
print("\nData Types:")
print(df_project.dtypes)
print("-" * 50 + "\n")
