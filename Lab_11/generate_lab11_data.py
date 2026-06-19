import os
import pandas as pd
import seaborn as sns

def generate_data():
    # Define folder structure
    lab_dir = r"a:\Data Analytics 2_0\New Labs\Lab_11"
    datasets_dir = os.path.join(lab_dir, "Datasets")
    os.makedirs(datasets_dir, exist_ok=True)
    
    print("Loading Seaborn's built-in Titanic dataset...")
    # Load seaborn built-in titanic
    df = sns.load_dataset('titanic')
    
    # Save the original titanic dataset to Datasets/titanic.csv
    csv_path = os.path.join(datasets_dir, "titanic.csv")
    df.to_csv(csv_path, index=False)
    print(f"Saved raw titanic dataset to {csv_path}")
    
    # Create a small dummy dataset for Part 5 (Appending) and save it
    dummy_data = {
        'survived': [0, 1],
        'pclass': [3, 1],
        'sex': ['male', 'female'],
        'age': [22.0, 36.0],
        'sibsp': [0, 1],
        'parch': [0, 0],
        'fare': [7.25, 71.2833],
        'embarked': ['S', 'C'],
        'class': ['Third', 'First'],
        'who': ['man', 'woman'],
        'adult_male': [True, False],
        'deck': [None, 'C'],
        'embark_town': ['Southampton', 'Cherbourg'],
        'alive': ['no', 'yes'],
        'alone': [True, False]
    }
    dummy_df = pd.DataFrame(dummy_data)
    dummy_csv_path = os.path.join(datasets_dir, "dummy_passengers.csv")
    dummy_df.to_csv(dummy_csv_path, index=False)
    print(f"Saved dummy passenger dataset to {dummy_csv_path}")
    print("Dataset generation completed successfully!")

if __name__ == "__main__":
    generate_data()
