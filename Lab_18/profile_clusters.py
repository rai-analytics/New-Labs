import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Load dataset
path = 'A:/Data_Analytics_2.0/New Labs/Lab_18/Datasets/globalterrorismdb_0718dist.csv'
df_terror = pd.read_csv(path, encoding='ISO-8859-1')
df_terror_clean = df_terror[['region_txt', 'attacktype1_txt', 'targtype1_txt', 'weaptype1_txt', 'nkill', 'nwound']].dropna()
df_terror_sample = df_terror_clean.sample(15000, random_state=42)

# One-hot encoding
X_terror = pd.get_dummies(df_terror_sample, columns=['region_txt', 'attacktype1_txt', 'targtype1_txt', 'weaptype1_txt'], drop_first=True)
scaler_t = StandardScaler()
X_t_scaled = scaler_t.fit_transform(X_terror)

# KMeans
km = KMeans(n_clusters=4, random_state=42, n_init=5)
labels = km.fit_predict(X_t_scaled)
df_terror_sample['Cluster'] = labels

# Profile each cluster
for c in sorted(df_terror_sample['Cluster'].unique()):
    subset = df_terror_sample[df_terror_sample['Cluster'] == c]
    region_val = subset['region_txt'].value_counts().idxmax()
    region_count = subset['region_txt'].value_counts().max()
    attack_val = subset['attacktype1_txt'].value_counts().idxmax()
    attack_count = subset['attacktype1_txt'].value_counts().max()
    target_val = subset['targtype1_txt'].value_counts().idxmax()
    target_count = subset['targtype1_txt'].value_counts().max()
    weapon_val = subset['weaptype1_txt'].value_counts().idxmax()
    weapon_count = subset['weaptype1_txt'].value_counts().max()
    avg_kill = subset['nkill'].mean()
    avg_wound = subset['nwound'].mean()
    print(f"=== Cluster {c} (Size: {len(subset)}) ===")
    print(f"Dominant Region: {region_val} ({region_count})")
    print(f"Dominant Attack: {attack_val} ({attack_count})")
    print(f"Dominant Target: {target_val} ({target_count})")
    print(f"Dominant Weapon: {weapon_val} ({weapon_count})")
    print(f"Avg Deaths: {avg_kill:.2f}, Avg Wounded: {avg_wound:.2f}\n")
