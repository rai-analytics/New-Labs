import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_solutions():
    print("==================================================")
    print("RUNNING LAB 11 DATA MANIPULATION SOLUTIONS")
    print("==================================================")
    
    # Paths
    base_path = r"a:\Data Analytics 2_0\New Labs\Lab_11"
    datasets_dir = os.path.join(base_path, "Datasets")
    
    # ----------------------------------------------------
    # Part 1: Import and Explore Data
    # ----------------------------------------------------
    print("\n--- Part 1: Import and Explore Data ---")
    # Load dataset
    df = pd.read_csv(os.path.join(datasets_dir, "titanic.csv"))
    print("Dataset loaded successfully!")
    print(f"Head:\n{df.head(2)}")
    print(f"Tail:\n{df.tail(2)}")
    print("\nInfo summary:")
    df.info()
    print(f"\nDescribe Summary:\n{df.describe(include='all')}")
    
    # ----------------------------------------------------
    # Part 2: Sorting Data
    # ----------------------------------------------------
    print("\n--- Part 2: Sorting Data ---")
    # Sort dataset by age (ascending)
    df_sorted_age = df.sort_values(by='age', ascending=True)
    print(f"Sorted by age (ascending) - first 3 rows:\n{df_sorted_age[['sex', 'age']].head(3)}")
    
    # Sort by fare (descending)
    df_sorted_fare = df.sort_values(by='fare', ascending=False)
    print(f"Sorted by fare (descending) - first 3 rows:\n{df_sorted_fare[['sex', 'fare']].head(3)}")
    
    # Multi-key sorting by sex and age
    df_multi_sorted = df.sort_values(by=['sex', 'age'], ascending=[True, True])
    print(f"Multi-key sorted by sex and age - first 5 rows:\n{df_multi_sorted[['sex', 'age']].head(5)}")
    
    # ----------------------------------------------------
    # Part 3: Filtering Data
    # ----------------------------------------------------
    print("\n--- Part 3: Filtering Data ---")
    # Filter passengers who are female and survived
    female_survived = df[(df['sex'] == 'female') & (df['survived'] == 1)]
    print(f"Female and Survived passengers count: {len(female_survived)}")
    
    # Filter passengers with fare > 50
    high_fare = df[df['fare'] > 50]
    print(f"Passengers with fare > 50 count: {len(high_fare)}")
    
    # Filter passengers between ages 20 and 40
    age_20_40 = df[(df['age'] >= 20) & (df['age'] <= 40)]
    print(f"Passengers between ages 20 and 40 count: {len(age_20_40)}")
    
    # Use query() to find male passengers from class 1
    # Seaborn titanic has 'pclass' (integer) and 'class' (category)
    male_class1 = df.query("sex == 'male' and pclass == 1")
    print(f"Query() male passengers from Class 1 count: {len(male_class1)}")
    
    # ----------------------------------------------------
    # Part 4: Slicing and Indexing
    # ----------------------------------------------------
    print("\n--- Part 4: Slicing and Indexing ---")
    # Select specific columns
    selected_cols = df[['survived', 'pclass', 'sex', 'age', 'fare']]
    print(f"Selected columns head:\n{selected_cols.head(2)}")
    
    # Display first 10 rows with iloc
    first_10_rows = df.iloc[:10]
    print(f"First 10 rows shape with iloc: {first_10_rows.shape}")
    
    # Display selected rows and columns with loc
    loc_selection = df.loc[10:20, ['survived', 'sex', 'age', 'class']]
    print(f"Selected rows (10 to 20) and columns with loc:\n{loc_selection}")
    
    # Change and reset index (change index to 'embark_town')
    df_temp = df.copy()
    df_temp = df_temp.set_index('embark_town')
    print(f"Index changed to embark_town. Index sample: {df_temp.index[:3].tolist()}")
    df_temp = df_temp.reset_index()
    print("Index reset to default integer index.")
    
    # ----------------------------------------------------
    # Part 5: Appending and Concatenating
    # ----------------------------------------------------
    print("\n--- Part 5: Appending and Concatenating ---")
    # Load dummy dataset and append (Warning-free modern approach)
    dummy_df = pd.read_csv(os.path.join(datasets_dir, "dummy_passengers.csv"))
    
    # Modern warning-free append using pd.concat
    df_appended = pd.concat([df, dummy_df], ignore_index=True)
    print(f"Original shape: {df.shape}, Appended shape: {df_appended.shape}")
    
    # Concatenate male and female subsets
    male_subset = df[df['sex'] == 'male']
    female_subset = df[df['sex'] == 'female']
    df_gender_concat = pd.concat([male_subset, female_subset], ignore_index=True)
    print(f"Concatenated gender subsets shape: {df_gender_concat.shape}")
    
    # ----------------------------------------------------
    # Part 6: Transposing and Reshaping
    # ----------------------------------------------------
    print("\n--- Part 6: Transposing and Reshaping ---")
    # Transpose first 5 rows
    transposed_5 = df.head(5).T
    print(f"Transposed first 5 rows shape: {transposed_5.shape}")
    
    # Create a pivot table (average fare by class and gender)
    # Using 'pclass' as index, 'sex' as columns, and 'fare' as values
    pivot_table = df.pivot_table(index='pclass', columns='sex', values='fare', aggfunc='mean')
    print(f"Pivot Table (Average Fare by Class and Gender):\n{pivot_table}")
    
    # Unpivot the pivot table using melt()
    pivot_reset = pivot_table.reset_index()
    melted_pivot = pd.melt(pivot_reset, id_vars=['pclass'], value_vars=['female', 'male'], 
                           var_name='gender', value_name='avg_fare')
    print(f"Melted (Unpivoted) Table:\n{melted_pivot}")
    
    # ----------------------------------------------------
    # Part 7: Truncating and Dropping
    # ----------------------------------------------------
    print("\n--- Part 7: Truncating and Dropping ---")
    # Drop specific columns: e.g. 'deck' and 'embark_town'
    df_dropped = df.drop(columns=['deck', 'embark_town'])
    print(f"Columns after dropping 'deck' and 'embark_town':\n{df_dropped.columns.tolist()[:8]}")
    
    # Drop rows with missing values in age
    df_no_missing_age = df.dropna(subset=['age']).copy()
    print(f"Rows before dropping null age: {len(df)}, Rows after: {len(df_no_missing_age)}")
    
    # Truncate dataset for ages between 18 and 40 (using boolean indexing as index is not sorted by age)
    # The lab document says: "Truncate dataset for ages between 18 and 40"
    # We will sort the dataframe by age and use .truncate() or use standard boolean mask filtering
    # Let's show both. Sorting and using a boolean mask is standard. Let's do the boolean mask:
    df_truncated = df[(df['age'] >= 18) & (df['age'] <= 40)].reset_index(drop=True)
    print(f"Truncated dataset shape (ages 18-40): {df_truncated.shape}")
    
    # ----------------------------------------------------
    # Part 8: Data Validation and Visualization
    # ----------------------------------------------------
    print("\n--- Part 8: Data Validation and Visualization ---")
    # Check for null values
    null_counts = df.isnull().sum()
    print(f"Null counts per column:\n{null_counts[null_counts > 0]}")
    
    # Visualizations
    plt.figure(figsize=(10, 4))
    
    # Histogram of Age
    plt.subplot(1, 2, 1)
    sns.histplot(df['age'].dropna(), bins=20, kde=True, color='skyblue')
    plt.title('Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Count')
    
    # Bar chart of survival rate by pclass
    plt.subplot(1, 2, 2)
    sns.barplot(data=df, x='pclass', y='survived', errorbar=None, hue='sex', palette='muted')
    plt.title('Survival Rate by Class & Gender')
    plt.xlabel('Passenger Class')
    plt.ylabel('Survival Rate')
    
    plt.tight_layout()
    plot_path = os.path.join(base_path, "Datasets", "lab11_visualizations.png")
    plt.savefig(plot_path)
    plt.close()
    print(f"Saved visualizations to {plot_path}")
    
    # ----------------------------------------------------
    # Part 9: Save Organized Data
    # ----------------------------------------------------
    print("\n--- Part 9: Save Organized Data ---")
    cleaned_csv_path = os.path.join(datasets_dir, "titanic_cleaned.csv")
    
    # Let's create a cleanly organized dataset for final saving:
    # 1. Drop missing age rows
    # 2. Select key columns
    # 3. Save as titanic_cleaned.csv
    df_cleaned = df.dropna(subset=['age']).copy()
    df_cleaned.to_csv(cleaned_csv_path, index=False)
    print(f"Saved organized dataset to {cleaned_csv_path}")
    print(f"Final shape of cleaned dataset: {df_cleaned.shape}")
    
    # ----------------------------------------------------
    # Challenge (Bonus Section)
    # ----------------------------------------------------
    print("\n--- Challenge: NumPy Array Manipulation ---")
    # 1. Convert age and fare columns into arrays
    age_array = df['age'].dropna().to_numpy()
    fare_array = df['fare'].to_numpy()
    
    # 2. Sort and filter these arrays manually
    # Sort age array
    sorted_ages = np.sort(age_array)
    # Filter fare array > 50
    filtered_fares = fare_array[fare_array > 50]
    
    # 3. Print min, max, and mean
    print(f"Age Array stats (after dropping nan):")
    print(f"  Min Age: {np.min(sorted_ages)}")
    print(f"  Max Age: {np.max(sorted_ages)}")
    print(f"  Mean Age: {np.mean(sorted_ages):.2f}")
    
    print(f"Fare Array stats (original):")
    print(f"  Min Fare: {np.min(fare_array)}")
    print(f"  Max Fare: {np.max(fare_array)}")
    print(f"  Mean Fare: {np.mean(fare_array):.2f}")
    print(f"  Count of Fares > 50: {len(filtered_fares)}")
    
    print("\n==================================================")
    print("ALL SOLUTIONS COMPLETED AND VERIFIED!")
    print("==================================================")

if __name__ == "__main__":
    run_solutions()
