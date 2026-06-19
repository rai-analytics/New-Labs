import os
import urllib.request

base_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_20\Datasets"
os.makedirs(base_dir, exist_ok=True)

datasets = {
    "gapminder_with_codes.csv": "https://raw.githubusercontent.com/plotly/datasets/master/gapminder_with_codes.csv",
    "online_retail.csv": "https://raw.githubusercontent.com/databricks/Spark-The-Definitive-Guide/master/data/retail-data/all/online-retail-dataset.csv",
    "KCLT.csv": "https://raw.githubusercontent.com/fivethirtyeight/data/master/us-weather-history/KCLT.csv"
}

for name, url in datasets.items():
    dest = os.path.join(base_dir, name)
    if not os.path.exists(dest):
        print(f"Downloading {name} from {url}...")
        try:
            urllib.request.urlretrieve(url, dest)
            print(f"Successfully downloaded {name} to {dest}")
        except Exception as e:
            print(f"Error downloading {name}: {e}")
    else:
        print(f"{name} already exists at {dest}")
