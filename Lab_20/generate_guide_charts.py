import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Directories
base_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_20"
datasets_dir = os.path.join(base_dir, "Datasets")
art_dir = r"C:\Users\Khayy\.gemini\antigravity\brain\12887bb0-d76b-410e-a7b2-0adbe400b2e3"

sns.set_theme(style="whitegrid")

# Load Datasets
df_gap = pd.read_csv(os.path.join(datasets_dir, "gapminder_with_codes.csv"))
df_raw_retail = pd.read_csv(os.path.join(datasets_dir, "online_retail.csv"), encoding='latin1')

# Clean E-Commerce
df_clean = df_raw_retail[(df_raw_retail['Quantity'] > 0) & (df_raw_retail['UnitPrice'] > 0)].copy()
df_clean = df_clean.dropna(subset=['CustomerID'])
df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])
df_clean['TotalRevenue'] = df_clean['Quantity'] * df_clean['UnitPrice']

# --- Chart 1: Histogram & KDE (Task 2) ---
plt.figure(figsize=(8, 5))
sns.histplot(df_gap['lifeExp'], kde=True, color="royalblue", edgecolor="black")
plt.title("Histogram with KDE Overlay (Life Expectancy)", fontsize=12, fontweight='bold')
plt.xlabel("Life Expectancy (Years)")
plt.ylabel("Count of Observations")
plt.savefig(os.path.join(base_dir, "Guide_Histogram.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- Chart 2: Box Plot (Task 7) ---
plt.figure(figsize=(8, 5))
sns.boxplot(data=df_clean, y='TotalRevenue', color='lightcoral')
plt.ylim(0, 100) # Zoom in for clear quartile visuals
plt.title("Box Plot (E-Commerce Transaction Revenue - Zoomed)", fontsize=12, fontweight='bold')
plt.ylabel("Total Revenue ($)")
plt.savefig(os.path.join(base_dir, "Guide_Boxplot.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- Chart 3: Scatter Plot (Task 4) ---
plt.figure(figsize=(8, 5))
sns.regplot(data=df_gap, x='gdpPercap', y='lifeExp', 
            scatter_kws={'alpha':0.4, 'color':'royalblue'}, 
            line_kws={'color':'crimson', 'lw':2})
plt.xscale('log')
plt.title("Scatter Plot with Regression Line (GDP vs. Life Expectancy)", fontsize=12, fontweight='bold')
plt.xlabel("GDP per Capita (USD, Log Scale)")
plt.ylabel("Life Expectancy (Years)")
plt.savefig(os.path.join(base_dir, "Guide_Scatter.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- Chart 4: Violin Plot (Task 12) ---
df_2007 = df_gap[df_gap['year'] == 2007]
plt.figure(figsize=(8, 5))
sns.violinplot(data=df_2007, x='continent', y='lifeExp', palette='Set2', inner='quartile')
plt.title("Violin Plot (Life Expectancy by Continent - 2007)", fontsize=12, fontweight='bold')
plt.xlabel("Continent")
plt.ylabel("Life Expectancy (Years)")
plt.savefig(os.path.join(base_dir, "Guide_Violin.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- Chart 5: Cohort Heatmap (Task 14) ---
df_cohort = df_clean.copy()
df_cohort['OrderMonth'] = df_cohort['InvoiceDate'].dt.to_period('M')
df_cohort['CohortMonth'] = df_cohort.groupby('CustomerID')['OrderMonth'].transform('min')
df_cohort['CohortPeriod'] = (df_cohort['OrderMonth'].dt.year - df_cohort['CohortMonth'].dt.year) * 12 + \
                            (df_cohort['OrderMonth'].dt.month - df_cohort['CohortMonth'].dt.month)
cohort_counts = df_cohort.groupby(['CohortMonth', 'CohortPeriod'])['CustomerID'].nunique().reset_index()
cohort_pivot = cohort_counts.pivot(index='CohortMonth', columns='CohortPeriod', values='CustomerID')
cohort_size = cohort_pivot.iloc[:, 0]
retention = cohort_pivot.divide(cohort_size, axis=0) * 100

plt.figure(figsize=(10, 6))
sns.heatmap(retention.iloc[:6, :6], annot=True, fmt='.1f', cmap='Blues', vmin=0, vmax=50) # Subset for clear reading
plt.title("Cohort Retention Heatmap (Truncated)", fontsize=12, fontweight='bold')
plt.ylabel("Cohort Starting Month")
plt.xlabel("Months Elapsed (Cohort Period)")
plt.savefig(os.path.join(base_dir, "Guide_Cohort.png"), dpi=150, bbox_inches='tight')
plt.close()

# Copy all created PNGs to the artifacts directory
files_to_copy = ["Guide_Histogram.png", "Guide_Boxplot.png", "Guide_Scatter.png", "Guide_Violin.png", "Guide_Cohort.png"]
for f in files_to_copy:
    src = os.path.join(base_dir, f)
    dst = os.path.join(art_dir, f)
    if os.path.exists(src):
        shutil_copy = True
        import shutil
        shutil.copyfile(src, dst)
        print(f"Copied {f} to artifacts directory.")
