import os
import shutil
import urllib.request

base_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_21"
datasets_dir = os.path.join(base_dir, "Datasets")
os.makedirs(datasets_dir, exist_ok=True)

# Copy titanic.csv from parent directory
src_titanic = r"a:\Data_Analytics_2.0\titanic.csv"
dst_titanic = os.path.join(datasets_dir, "titanic.csv")

if os.path.exists(src_titanic):
    shutil.copy2(src_titanic, dst_titanic)
    print(f"Copied titanic.csv from {src_titanic} to {dst_titanic}")
else:
    print(f"Error: Source titanic.csv not found at {src_titanic}")

# Download winequality-red.csv
wine_url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/winequality-red.csv"
dst_wine = os.path.join(datasets_dir, "winequality-red.csv")

if not os.path.exists(dst_wine):
    print(f"Downloading winequality-red.csv from {wine_url}...")
    try:
        urllib.request.urlretrieve(wine_url, dst_wine)
        print(f"Successfully downloaded winequality-red.csv to {dst_wine}")
    except Exception as e:
        print(f"Error downloading Wine Quality dataset: {e}")
else:
    print(f"winequality-red.csv already exists at {dst_wine}")
