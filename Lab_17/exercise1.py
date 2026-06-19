import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Define paths to existing datasets in your vault
titanic_path = r"A:\Data_Analytics_2.0\New Labs\Lab_6\Datasets\titanic_train.csv"
spotify_path = r"A:\Data_Analytics_2.0\New Labs\Lab_6\Datasets\spotify_songs.csv"
happiness_path = r"A:\Data_Analytics_2.0\New Labs\Lab_6\Datasets\world_happiness.csv"

# =====================================================================
# Task 1: Load Titanic, Display shape, dtypes, first 10 rows
# =====================================================================
print("--- TASK 1: Loading Titanic ---")
df_titanic = pd.read_csv(titanic_path)
print("Shape:", df_titanic.shape)
print("\nData Types:\n", df_titanic.dtypes)
print("\nFirst 10 Rows:\n", df_titanic.head(10))

# =====================================================================
# Task 2: Compute stats for numeric columns (mean, median, std, min, max, skewness, kurtosis)
# =====================================================================
print("\n--- TASK 2: Numeric Statistics ---")
numeric_cols = df_titanic.select_dtypes(include=[np.number]).columns
stats_df = pd.DataFrame(index=['mean', 'median', 'std', 'min', 'max', 'skewness', 'kurtosis'])

for col in numeric_cols:
    stats_df[col] = [
        df_titanic[col].mean(),
        df_titanic[col].median(),
        df_titanic[col].std(),
        df_titanic[col].min(),
        df_titanic[col].max(),
        df_titanic[col].skew(),
        df_titanic[col].kurt()
    ]
print(stats_df)

# =====================================================================
# Task 3: Visualizations (Age Histogram & Survival counts by Class)
# =====================================================================
print("\n--- TASK 3: Generating Visualizations (Age & Survival) ---")
plt.figure(figsize=(12, 5))

# 1. Histogram of Passenger Ages
plt.subplot(1, 2, 1)
sns.histplot(df_titanic['Age'].dropna(), bins=20, kde=True, color='royalblue')
plt.title('Passenger Age Distribution (Titanic)')
plt.xlabel('Age')
plt.ylabel('Count')

# 2. Bar Chart showing Survival Counts by Passenger Class
plt.subplot(1, 2, 2)
sns.countplot(data=df_titanic, x='Pclass', hue='Survived', palette='Set2')
plt.title('Survival Counts by Passenger Class')
plt.xlabel('Passenger Class (Pclass)')
plt.ylabel('Count')
plt.legend(['Deceased', 'Survived'])

plt.tight_layout()
plt.show()

# =====================================================================
# Task 4: Load Spotify, Correlation Heatmap of Audio Features
# =====================================================================
print("\n--- TASK 4: Spotify Audio Features Heatmap ---")
df_spotify = pd.read_csv(spotify_path)

# Filter numeric audio features
audio_features = ['danceability', 'energy', 'key', 'loudness', 'mode', 
                  'speechiness', 'acousticness', 'instrumentalness', 
                  'liveness', 'valence', 'tempo']
# Keep only features that exist in the columns
valid_features = [f for f in audio_features if f in df_spotify.columns]

if valid_features:
    corr_matrix = df_spotify[valid_features].corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Heatmap of Spotify Audio Features')
    plt.show()
else:
    print("No valid Spotify audio features found in the dataset columns.")

# =====================================================================
# Task 5: Load World Happiness, Sorted Bar Chart of Top 20 Happiest Countries
# =====================================================================
print("\n--- TASK 5: Top 20 Happiest Countries ---")
df_happiness = pd.read_csv(happiness_path)

# Find the columns for Country and Score (handles different year headers like 'Country', 'Country or region')
country_col = [col for col in df_happiness.columns if 'country' in col.lower()][0]
score_col = [col for col in df_happiness.columns if 'score' in col.lower() or 'happiness' in col.lower()][0]

df_top20 = df_happiness.sort_values(by=score_col, ascending=False).head(20)

plt.figure(figsize=(12, 6))
sns.barplot(data=df_top20, x=score_col, y=country_col, palette='viridis')
plt.title('Top 20 Happiest Countries in the World')
plt.xlabel('Happiness Score')
plt.ylabel('Country')
plt.tight_layout()
plt.show()
