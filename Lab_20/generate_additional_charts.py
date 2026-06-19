import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Directories
base_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_20"
datasets_dir = os.path.join(base_dir, "Datasets")
art_dir = r"C:\Users\Khayy\.gemini\antigravity\brain\12887bb0-d76b-410e-a7b2-0adbe400b2e3"

# Load data
df_gap = pd.read_csv(os.path.join(datasets_dir, "gapminder_with_codes.csv"))
df_weath = pd.read_csv(os.path.join(datasets_dir, "KCLT.csv"))

# --- 1. Geospatial Choropleth Map ---
df_2007 = df_gap[df_gap['year'] == 2007]
fig_map = px.choropleth(df_2007, 
                        locations="iso_alpha", 
                        color="lifeExp", 
                        hover_name="country",
                        color_continuous_scale=px.colors.sequential.Plasma,
                        title="Geospatial Map: Life Expectancy by Country (2007)")
fig_map.update_layout(margin={"r":0,"t":40,"l":0,"b":0})
# Write static image using kaleido
fig_map.write_image(os.path.join(base_dir, "Guide_Choropleth.png"), width=800, height=500)

# --- 2. Volatility Time Series ("Heartbeat Plot") ---
# We calculate daily temperature changes to show high volatility
df_weath['date'] = pd.to_datetime(df_weath['date'])
df_weath.set_index('date', inplace=True)
temp_change = df_weath['actual_mean_temp'].diff().dropna()

plt.figure(figsize=(10, 4))
plt.plot(temp_change.index, temp_change.values, color="darkcyan", lw=1.2)
plt.title("Time Series Volatility Plot ('Heartbeat Plot' - Daily Temp Changes)", fontsize=12, fontweight='bold')
plt.xlabel("Date")
plt.ylabel("Temperature Change (°F)")
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(base_dir, "Guide_Volatility.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- 3. PCA Scree Plot ---
# Simulated scree plot for illustration
variance_explained = [0.52, 0.12, 0.09, 0.07, 0.05, 0.04, 0.03, 0.03, 0.03, 0.02]
cum_variance = np.cumsum(variance_explained)

plt.figure(figsize=(8, 4.5))
plt.bar(range(1, 11), variance_explained, alpha=0.6, color='steelblue', label='Individual Variance')
plt.step(range(1, 11), cum_variance, where='mid', color='red', lw=2, label='Cumulative Variance')
plt.title("PCA Scree Plot (Variance Explained by Component)", fontsize=12, fontweight='bold')
plt.xlabel("Principal Components")
plt.ylabel("Variance Ratio")
plt.xticks(range(1, 11))
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(base_dir, "Guide_Scree.png"), dpi=150, bbox_inches='tight')
plt.close()

# Copy created PNGs to the artifacts directory
files_to_copy = ["Guide_Choropleth.png", "Guide_Volatility.png", "Guide_Scree.png"]
import shutil
for f in files_to_copy:
    src = os.path.join(base_dir, f)
    dst = os.path.join(art_dir, f)
    if os.path.exists(src):
        shutil.copyfile(src, dst)
        print(f"Copied {f} to artifacts directory.")
