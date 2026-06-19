import pandas as pd

# ==========================================
# Section 1: Basic Lists and Tuples
# ==========================================
print("--- Task 1: Create and manipulate lists ---")
scores = [88, 92, 79, 93, 85]
print("Scores:", scores)

average = sum(scores) / len(scores)
print("Average Score:", average)

# Adding another score
scores.append(90)
print("Scores after adding an element:", scores)

# Removing a value
scores.remove(79)
print("Scores after removing an element:", scores)
print("\n")


print("--- Task 2: Explore tuples ---")
subjects = ("Math", "Science", "History", "English")
print("Subjects:", subjects)
print("\n")


# ==========================================
# Section 2: Tables, Rows, and Columns with Pandas
# ==========================================
print("--- Task 3: Create a table (DataFrame) ---")
data = {
    "Student": ["Ali", "Sara", "John", "Ayesha"],
    "Math": [88, 92, 79, 93],
    "Science": [90, 85, 88, 95]
}

df = pd.DataFrame(data)
print(df)
print("\nAccessing Science column:")
print(df['Science'])
print("\n")


print("--- Task 4: Add and remove columns ---")
df["Average"] = (df["Math"] + df["Science"]) / 2
df.drop("Math", axis=1, inplace=True)
print(df)
print("\n")


# ==========================================
# Section 3: Data Extraction and Transformation
# ==========================================
print("--- Task 5: Sorting and filtering data ---")
high_achievers = df[df["Average"] > 90]
print(high_achievers)
print("\n")


print("--- Task 6: Combine multiple tables ---")
data2 = {
    "Student": ["Ali", "Sara", "John", "Ayesha"],
    "Attendance": [95, 98, 90, 100]
}

df2 = pd.DataFrame(data2)
merged = pd.merge(df, df2, on="Student")
print("Merged DataFrame:")
print(merged)
print("\n")


print("--- Challenge: Add Final_Score column ---")
merged["Final_Score"] = (merged["Average"] * 0.8) + (merged["Attendance"] * 0.2)
print(merged)
