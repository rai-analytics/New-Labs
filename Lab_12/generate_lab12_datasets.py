import os
import pandas as pd
import numpy as np

def generate_datasets():
    datasets_dir = r"a:\Data Analytics 2_0\New Labs\Lab_12\Datasets"
    os.makedirs(datasets_dir, exist_ok=True)
    
    print("Generating mock datasets for Lab 12...")
    
    # 1. DelayedFlights.csv (Task 11)
    np.random.seed(42)
    carriers = ['AA', 'DL', 'UA', 'WN', 'US', 'NW']
    airports = ['JFK', 'LAX', 'ORD', 'ATL', 'DEN', 'SFO', 'DAL', 'HOU']
    flights_data = {
        'Year': [2008] * 200,
        'Month': np.random.randint(1, 13, size=200),
        'UniqueCarrier': np.random.choice(carriers, size=200),
        'FlightNum': np.random.randint(100, 2000, size=200),
        'Origin': np.random.choice(airports, size=200),
        'Dest': np.random.choice(airports, size=200),
        'ArrDelay': [np.nan if np.random.rand() < 0.15 else float(np.random.randint(-15, 200)) for _ in range(200)]
    }
    # Enforce Origin != Dest
    df_flights = pd.DataFrame(flights_data)
    df_flights.loc[df_flights['Origin'] == df_flights['Dest'], 'Dest'] = 'ORD'
    df_flights.to_csv(os.path.join(datasets_dir, "DelayedFlights.csv"), index=False)
    print(" - Generated DelayedFlights.csv")

    # 2. pokemon.csv (Task 12)
    pokemon_names = ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard',
                     'Squirtle', 'Wartortle', 'Blastoise', 'Pikachu', 'Raichu', 'Mewtwo', 'Rayquaza',
                     'Arceus', 'Kyogre', 'Groudon', 'Lugia', 'Ho-Oh', 'Dialga', 'Palkia',
                     'Dragonite', 'Snorlax', 'Lapras', 'Gyarados', 'Eevee', 'Mew', 'Celebi']
    types = ['grass', 'grass', 'grass', 'fire', 'fire', 'fire',
             'water', 'water', 'water', 'electric', 'electric', 'psychic', 'dragon',
             'normal', 'water', 'ground', 'psychic', 'fire', 'steel', 'water',
             'dragon', 'normal', 'water', 'water', 'normal', 'psychic', 'grass']
    hp = [45, 60, 80, 39, 58, 78, 44, 59, 79, 35, 60, 106, 105, 120, 100, 100, 106, 106, 100, 90, 91, 160, 130, 95, 55, 100, 100]
    attack = [49, 62, 82, 52, 64, 84, 48, 63, 83, 55, 90, 110, 150, 120, 100, 150, 90, 130, 120, 120, 134, 110, 85, 125, 55, 100, 100]
    defense = [49, 63, 83, 43, 58, 78, 65, 80, 100, 40, 55, 90, 90, 120, 90, 140, 130, 90, 120, 100, 95, 65, 80, 79, 50, 100, 100]
    sp_attack = [65, 80, 100, 60, 80, 109, 50, 65, 85, 50, 90, 154, 150, 120, 150, 100, 90, 110, 150, 150, 100, 65, 85, 60, 45, 100, 100]
    is_legendary = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1]
    
    # Fill remaining rows to reach ~100 rows
    for i in range(27, 100):
        pokemon_names.append(f"Poke-{i}")
        types.append(np.random.choice(['grass', 'fire', 'water', 'bug', 'normal', 'poison', 'electric', 'ground']))
        hp.append(int(np.random.randint(30, 150)))
        attack.append(int(np.random.randint(30, 160)))
        defense.append(int(np.random.randint(30, 150)))
        sp_attack.append(int(np.random.randint(30, 150)))
        is_legendary.append(1 if np.random.rand() < 0.1 else 0)
        
    df_pokemon = pd.DataFrame({
        'name': pokemon_names,
        'type1': types,
        'hp': hp,
        'attack': attack,
        'defense': defense,
        'sp_attack': sp_attack,
        'is_legendary': is_legendary
    })
    df_pokemon['total'] = df_pokemon['hp'] + df_pokemon['attack'] + df_pokemon['defense'] + df_pokemon['sp_attack']
    df_pokemon.to_csv(os.path.join(datasets_dir, "pokemon.csv"), index=False)
    print(" - Generated pokemon.csv")

    # 3. ratings_batch1.csv and ratings_batch2.csv (Task 13)
    # We want some overlapping userId-movieId pairs to showcase deduplication
    ratings_1 = {
        'userId': [1, 1, 1, 2, 2, 2, 3, 3, 4, 4] * 10,
        'movieId': [31, 1029, 1061, 10, 17, 95, 60, 110, 25, 50] * 10,
        'rating': np.random.choice([2.5, 3.0, 3.5, 4.0, 4.5, 5.0], size=100),
        'timestamp': np.random.randint(1260759000, 1260762000, size=100)
    }
    ratings_2 = {
        'userId': [1, 1, 2, 2, 3, 3, 4, 4, 5, 5] * 10,
        'movieId': [31, 200, 10, 500, 60, 800, 25, 999, 10, 31] * 10,
        'rating': np.random.choice([1.0, 2.0, 3.0, 4.0, 5.0], size=100),
        # timestamps in batch 2 are more recent
        'timestamp': np.random.randint(1260763000, 1260766000, size=100)
    }
    pd.DataFrame(ratings_1).to_csv(os.path.join(datasets_dir, "ratings_batch1.csv"), index=False)
    pd.DataFrame(ratings_2).to_csv(os.path.join(datasets_dir, "ratings_batch2.csv"), index=False)
    print(" - Generated ratings_batch1.csv and ratings_batch2.csv")

    # 4. all_stocks_5yr.csv (Task 14)
    dates = pd.date_range(start="2013-02-08", periods=30).strftime('%Y-%m-%d').tolist()
    tickers = ['A', 'AAL', 'AAPL', 'ABBV', 'MSFT', 'GOOG']
    stock_rows = []
    for ticker in tickers:
        base_price = np.random.randint(20, 100)
        for date in dates:
            close_val = base_price + np.random.normal(0, 2)
            open_val = close_val + np.random.normal(0, 0.5)
            high_val = max(close_val, open_val) + np.random.uniform(0.1, 1.0)
            low_val = min(close_val, open_val) - np.random.uniform(0.1, 1.0)
            volume = np.random.randint(100000, 5000000)
            stock_rows.append({
                'date': date,
                'open': round(open_val, 2),
                'high': round(high_val, 2),
                'low': round(low_val, 2),
                'close': round(close_val, 2),
                'volume': volume,
                'Name': ticker
            })
    pd.DataFrame(stock_rows).to_csv(os.path.join(datasets_dir, "all_stocks_5yr.csv"), index=False)
    print(" - Generated all_stocks_5yr.csv")

    # 5. WA_Fn-UseC_-HR-Employee-Attrition.csv (Task 15)
    departments = ['Sales', 'R&D', 'Human Resources']
    hr_data = {
        'Age': np.random.randint(18, 60, size=150),
        'Attrition': np.random.choice(['Yes', 'No'], p=[0.16, 0.84], size=150),
        'Department': np.random.choice(departments, size=150),
        'Education': np.random.randint(1, 6, size=150),
        'JobSatisfaction': np.random.randint(1, 5, size=150),
        'MonthlyIncome': np.random.randint(2000, 20000, size=150),
        'YearsAtCompany': np.random.randint(0, 20, size=150),
        'Gender': np.random.choice(['Male', 'Female'], size=150),
        'JobRole': np.random.choice(['Sales Executive', 'Research Scientist', 'Laboratory Technician', 'Manufacturing Director', 'Healthcare Representative', 'Manager'], size=150),
        'MaritalStatus': np.random.choice(['Single', 'Married', 'Divorced'], size=150),
        'NumCompaniesWorked': np.random.randint(0, 10, size=150),
        'OverTime': np.random.choice(['Yes', 'No'], size=150),
        'PercentSalaryHike': np.random.randint(11, 26, size=150),
        'PerformanceRating': np.random.choice([3, 4], p=[0.85, 0.15], size=150),
        'TotalWorkingYears': np.random.randint(0, 40, size=150),
        'WorkLifeBalance': np.random.randint(1, 5, size=150),
        'YearsInCurrentRole': np.random.randint(0, 15, size=150),
        'YearsSinceLastPromotion': np.random.randint(0, 15, size=150),
        'YearsWithCurrManager': np.random.randint(0, 15, size=150),
        'EducationField': np.random.choice(['Life Sciences', 'Medical', 'Marketing', 'Technical Degree', 'Other'], size=150)
    }
    pd.DataFrame(hr_data).to_csv(os.path.join(datasets_dir, "WA_Fn-UseC_-HR-Employee-Attrition.csv"), index=False)
    print(" - Generated WA_Fn-UseC_-HR-Employee-Attrition.csv")
    print("All Lab 12 mock datasets generated successfully!")

if __name__ == "__main__":
    generate_datasets()
