import pandas as pd

urls = {
    "world_happiness_2023.csv": "https://raw.githubusercontent.com/YadamaNarendraReddy/World_Happiness_-2022-2024-/main/raw/world_happiness_2023.csv",
    "covid_19_data.csv": "https://raw.githubusercontent.com/SR1998/Cov19-Dashboard/master/covid_19_data.csv"
}

for name, url in urls.items():
    print(f"Testing {name} from {url}...")
    try:
        df = pd.read_csv(url)
        print(f"-> SUCCESS: {name} loaded. Shape: {df.shape}")
        print(df.head(2))
        print("-" * 50)
    except Exception as e:
        print(f"-> FAILED: {name} - {e}")
        print("-" * 50)
