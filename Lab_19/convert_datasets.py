import os
import pandas as pd

datasets_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_19\Datasets"

# 1. Rename WHR2023.csv to world_happiness_2023.csv
whr_old = os.path.join(datasets_dir, "WHR2023.csv")
whr_new = os.path.join(datasets_dir, "world_happiness_2023.csv")

if os.path.exists(whr_old):
    if os.path.exists(whr_new):
        os.remove(whr_new)
    os.rename(whr_old, whr_new)
    print("Successfully renamed WHR2023.csv to world_happiness_2023.csv")
else:
    print("WHR2023.csv not found (maybe already renamed)")

# 2. Format titanic.csv to standard capitalized Kaggle format
titanic_path = os.path.join(datasets_dir, "titanic.csv")
if os.path.exists(titanic_path):
    print("Formatting titanic.csv columns...")
    df_t = pd.read_csv(titanic_path)
    if 'survived' in df_t.columns:
        rename_titanic = {
            'survived': 'Survived',
            'pclass': 'Pclass',
            'sex': 'Sex',
            'age': 'Age',
            'sibsp': 'SibSp',
            'parch': 'Parch',
            'fare': 'Fare',
            'embarked': 'Embarked'
        }
        df_t = df_t.rename(columns=rename_titanic)
        # Add a placeholder Name column if missing
        if 'Name' not in df_t.columns:
            df_t['Name'] = "Passenger " + df_t.index.astype(str)
        df_t.to_csv(titanic_path, index=False)
        print("Successfully formatted titanic.csv columns!")
    else:
        print("titanic.csv is already in capitalized format")
else:
    print("titanic.csv not found")

# 3. Convert owid-covid-data.csv to covid_19_data.csv matching JHU schema
covid_old = os.path.join(datasets_dir, "owid-covid-data.csv")
covid_new = os.path.join(datasets_dir, "covid_19_data.csv")

if os.path.exists(covid_old):
    print("Loading owid-covid-data.csv (this may take a few seconds)...")
    df_owid = pd.read_csv(covid_old)
    
    print("Cleaning and filtering regional duplicates...")
    # Exclude regional aggregates (iso_code starting with 'OWID_') to prevent double-counting
    df_owid = df_owid[~df_owid['iso_code'].str.startswith('OWID_', na=False)]
    
    print("Forward-filling cumulative statistics per country...")
    # Forward-fill to propagate cumulative values to latest dates
    df_owid['total_cases'] = df_owid.groupby('location')['total_cases'].ffill().fillna(0)
    df_owid['total_deaths'] = df_owid.groupby('location')['total_deaths'].ffill().fillna(0)
    
    print("Transforming to JHU schema...")
    df_jhu = pd.DataFrame()
    
    # Map columns
    df_jhu['SNo'] = range(1, len(df_owid) + 1)
    
    # Convert date to JHU's MM/DD/YYYY format
    df_jhu['ObservationDate'] = pd.to_datetime(df_owid['date']).dt.strftime('%m/%d/%Y')
    
    df_jhu['Province/State'] = None
    df_jhu['Country/Region'] = df_owid['location']
    df_jhu['Last Update'] = df_jhu['ObservationDate']
    
    # Confirmed, Deaths, Recovered
    df_jhu['Confirmed'] = df_owid['total_cases'].astype(int)
    df_jhu['Deaths'] = df_owid['total_deaths'].astype(int)
    df_jhu['Recovered'] = 0  # OWID does not track cumulative recoveries
    
    print(f"Saving to {covid_new}...")
    df_jhu.to_csv(covid_new, index=False)
    print("Successfully converted COVID-19 dataset!")
else:
    print("owid-covid-data.csv not found (maybe already converted)")
