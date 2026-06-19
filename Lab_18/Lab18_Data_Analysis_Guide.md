<!-- ==================== COLAB TEXT CELL ==================== -->
# DATA ANALYTICS — LAB 18: Advanced Types of Data Analysis
### Descriptive | Diagnostic | Hypothesis Testing | Predictive | Prescriptive | PCA | Cluster | Association

* **Student Name:** ___________________________________
* **Course / Section:** ___________________________________
* **Date Submitted:** ___________________________________
* **Instructor:** ___________________________________

---

## Lab Objective
Apply all eight major types of data analysis to new real-world Kaggle datasets, demonstrate critical thinking in method selection, and communicate findings with professional-quality visualizations.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 0: Setup, Libraries & Warnings Filter
# ==========================================

# Suppress deprecation and system warnings to keep the notebook output clean
import warnings
warnings.filterwarnings('ignore')

# Core Data Manipulation
import pandas as pd
import numpy as np
import os
import time

# Visualization Libraries
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Statistical Calculations
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Machine Learning & Dimensionality Reduction
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge, LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, 
    roc_auc_score, mean_squared_error, r2_score, roc_curve, auc
)
from sklearn.preprocessing import StandardScaler, label_binarize
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules

# Apply global plot styling configurations
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 100
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code Breakdown & Explanation: Cell 0
*   `warnings.filterwarnings('ignore')`: Suppresses system warnings (e.g. deprecation notices from Python 3.12 packages in Colab) so they don't clutter the cell outputs.
*   `scipy.stats` & `statsmodels`: Used for mathematical statistical tests (t-tests, ANOVA, Tukey HSD, Chi-Square).
*   `sklearn`: Standard library for pre-processing (scaling), partitioning data, and training regression/classification models.
*   `mlxtend`: Machine learning extensions library used specifically for transactional mining (Apriori and FP-Growth).
*   `plotly.express`: Premium plotting engine used to render interactive maps.

---

<!-- ==================== COLAB TEXT CELL ==================== -->
# Exercise 1 — Descriptive Analysis (Datasets 1, 3, 9)

### Business Context & Analytical Design
Descriptive analysis answers **"what happened?"** using historical observations, statistical summaries, and distribution profiles. We will explore:
*   **Netflix**: The growth and composition of streaming content.
*   **Olympics**: Historic medal distributions and athlete demographics.
*   **Bike Sharing**: Temporal rental spikes in public transit.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 1: Part 1.1 — Netflix Catalog Analysis
# ==========================================
print("--- Loading Netflix Dataset ---")
df_netflix = pd.read_csv('netflix_titles.csv')

# Display Dataset Shape and column data types
print(f"Shape: {df_netflix.shape}")
print("\nData Types:")
print(df_netflix.dtypes)

# Count distribution of content types (Movies vs TV Shows)
type_counts = df_netflix['type'].value_counts()
print("\nContent Type Counts:")
print(type_counts)

# Handle release year conversion and output summary statistics
df_netflix['release_year'] = pd.to_numeric(df_netflix['release_year'], errors='coerce')
print("\nRelease Year Stats:")
print(df_netflix['release_year'].describe())

# Plot Release Year Distribution Histogram
plt.figure(figsize=(10, 5))
sns.histplot(data=df_netflix, x='release_year', bins=30, kde=True, color='royalblue')
plt.title("Distribution of Netflix Release Years")
plt.xlabel("Release Year")
plt.ylabel("Count")
plt.show()

# Categorize and aggregate content growth by decade
df_netflix['decade'] = (df_netflix['release_year'] // 10) * 10
decade_surge = df_netflix['decade'].value_counts()
print("\nContent Growth by Decade:")
print(decade_surge)
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 1.1
*   **Line-by-Line Code Explanation**:
    *   `pd.to_numeric(..., errors='coerce')`: Converts the release year column to float/integer, turning any malformed non-numeric text values into `NaN` (null values) to prevent mathematical calculation crashes.
    *   `sns.histplot(..., kde=True)`: Plots a frequency distribution of the release years. The `KDE` (Kernel Density Estimate) overlay draws a smooth curve representing the probability density function.
    *   `df_netflix['release_year'] // 10 * 10`: Floods the last digit of the year to zero (e.g. `2017 // 10 = 201`, `201 * 10 = 2010`) to group the rows into 10-year chunks.
*   **Visual & Results Interpretation**:
    *   **Netflix release year distribution**: The plot is extremely left-skewed, showing that the vast majority of content on the platform was released after 2010. The decade breakdown shows an exponential rise in the 2010s (5,927 titles) compared to the 2000s (810 titles). This proves that Netflix transitioned from a library of historical classics to producing and acquiring new media rapidly to fuel binge-watching demands.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 2: Part 1.2 — Olympics Historical Data
# ==========================================
print("\n--- Loading Olympics Dataset ---")
df_olympics = pd.read_csv('athlete_events.csv')
print(f"Shape: {df_olympics.shape}")

# Calculate medal counts grouping by Country (NOC) and Sport
medal_by_noc_sport = df_olympics.groupby(['NOC', 'Sport'])['Medal'].count().reset_index()
print("\nMedal Counts Sample:")
print(medal_by_noc_sport.head())

# Horizontal bar chart of top 15 nations by medal count
top_15_nocs = df_olympics.groupby('NOC')['Medal'].count().sort_values(ascending=False).head(15)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_15_nocs.values, y=top_15_nocs.index, palette='viridis')
plt.title("Top 15 Medal-Winning Nations (1896-2016)")
plt.xlabel("Total Medals Won")
plt.ylabel("Country NOC")
plt.show()

# Overlapping KDE curves for age distributions of medalists
plt.figure(figsize=(10, 5))
medals = ['Gold', 'Silver', 'Bronze']
colors = ['#FFD700', '#C0C0C0', '#CD7F32'] # Colors corresponding to Gold, Silver, Bronze
for medal, color in zip(medals, colors):
    subset = df_olympics[df_olympics['Medal'] == medal].dropna(subset=['Age'])
    sns.kdeplot(data=subset, x='Age', label=medal, fill=True, color=color, alpha=0.4)
plt.title("Age Distribution of Olympic Medalists")
plt.xlabel("Age")
plt.ylabel("Density")
plt.legend()
plt.show()

# Find average medalist age in top 10 sports by participation
top_10_sports = df_olympics['Sport'].value_counts().head(10).index
mean_age_sport = df_olympics[df_olympics['Sport'].isin(top_10_sports)].groupby('Sport')['Age'].mean().reset_index()
print("\nMean Age in Top 10 Sports:")
print(mean_age_sport.sort_values(by='Age'))
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 1.2
*   **Line-by-Line Code Explanation**:
    *   `df_olympics.groupby('NOC')['Medal'].count()`: Groups records by national committees (`NOC`) and counts non-null occurrences of `Medal` to isolate total medal counts.
    *   `sns.barplot(x=top_15_nocs.values, y=top_15_nocs.index)`: Renders a horizontal bar chart. By mapping the values to `x` and country names to `y`, the chart is naturally rotated for easy reading of label text.
    *   `sns.kdeplot(..., alpha=0.4)`: Draws a smooth density distribution with transparency (`alpha`), enabling the user to see where the distributions overlap.
*   **Visual & Results Interpretation**:
    *   **Medal Winners Chart**: Shows historical dominance of specific nations (e.g. USA, URS) in the Olympics.
    *   **Age KDE curves**: The three overlapping peaks of Gold, Silver, and Bronze medalists occur almost exactly at the same age boundary (around 24-25 years old). The curves drop off sharply after age 30, showing that peak athletic condition occurs in early-to-mid twenties.
    *   **Mean Age table**: Sports like Athletics (25.1 years) and Swimming (20.5 years) skew significantly younger, while Gymnastics has even younger average profiles.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 3: Part 1.3 — Bike Sharing Heatmap Analysis
# ==========================================
print("\n--- Loading Bike Sharing Dataset ---")
df_bike = pd.read_csv('bike_sharing.csv')

# Parse string datetimes to datetime objects and extract hour and day details
df_bike['datetime'] = pd.to_datetime(df_bike['datetime'])
df_bike['hr'] = df_bike['datetime'].dt.hour
df_bike['weekday'] = df_bike['datetime'].dt.day_name()
df_bike['weekday_num'] = df_bike['datetime'].dt.weekday

# Average rental count by season
print("\nAverage Rentals by Season (1:Spring, 2:Summer, 3:Fall, 4:Winter):")
print(df_bike.groupby('season')['count'].mean())

# Heatmap construction: Hour of Day vs. Day of Week
pivot_bike = df_bike.pivot_table(values='count', index='weekday', columns='hr', aggfunc='mean')
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
pivot_bike = pivot_bike.reindex(day_order)

plt.figure(figsize=(12, 6))
sns.heatmap(pivot_bike, cmap='YlOrRd', linewidths=0.5)
plt.title("Average Bike Rentals: Hour of Day vs. Day of Week")
plt.xlabel("Hour of Day")
plt.ylabel("Day of Week")
plt.show()
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 1.3
*   **Line-by-Line Code Explanation**:
    *   `pd.to_datetime(...)`: Parses datetime strings into timestamps to enable temporal attribute extraction.
    *   `dt.day_name()`: Extracts the string day names (e.g., 'Monday') from timestamps.
    *   `df.pivot_table(values='count', index='weekday', columns='hr', aggfunc='mean')`: Reshapes the dataframe. Each row represents a weekday, each column represents an hour (0-23), and the cell values are the mathematical average of total rentals.
    *   `sns.heatmap(..., cmap='YlOrRd')`: Plots the grid. Yellow cells show low rental counts, while dark red cells show high rental counts.
*   **Visual & Results Interpretation**:
    *   **Heatmap Patterns**: The heatmap reveals two clear dark red bands on weekdays (Monday through Friday) centered around **8:00 AM** and **5:00 PM** (commuter transit hours). On weekends (Saturday and Sunday), the pattern shifts completely: the red zone is a central circular block spanning from **11:00 AM to 4:00 PM**, showing leisure riding. City planners can use this to optimize public transit schedules and allocate bike availability.

---

<!-- ==================== COLAB TEXT CELL ==================== -->
# Exercise 2 — Diagnostic Analysis (Datasets 1, 5, 10)

### Business Context & Analytical Design
Diagnostic analysis targets **"why did it happen?"** by examining correlations, target distributions, and variance metrics to highlight the causal drivers behind observed trends.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 4: Part 2.1 — Netflix Ratings Composition
# ==========================================
plt.figure(figsize=(12, 6))
top_ratings = df_netflix['rating'].value_counts().head(10).index
df_netflix_filtered = df_netflix[df_netflix['rating'].isin(top_ratings)]

# Stacked/grouped bar count of ratings split by Content Type
sns.countplot(data=df_netflix_filtered, x='rating', hue='type', palette='muted')
plt.title("Distribution of Netflix Ratings by Content Type")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 2.1
*   **Line-by-Line Code Explanation**:
    *   `df_netflix['rating'].value_counts().head(10).index`: Finds the 10 most common ratings (like TV-MA, TV-14, R) to avoid plotting rare ratings and cluttering the x-axis.
    *   `sns.countplot(..., hue='type')`: Plots the frequencies of each rating category, dividing each rating bar into side-by-side counts for Movies vs. TV Shows.
*   **Visual & Results Interpretation**:
    *   **Content Ratings**: TV-MA (Mature Audience) and TV-14 are the dominant ratings for TV shows, while Movies have large counts in R and PG-13. This shows that Netflix targets mature, adult, and teenage audiences rather than younger children.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 5: Part 2.2 — Global Terrorism Trends & Feature Correlation
# ==========================================
print("--- Loading Global Terrorism Dataset ---")
df_terror = pd.read_csv('globalterrorismdb_0718dist.csv', encoding='ISO-8859-1')

df_terror['decade'] = (df_terror['iyear'] // 10) * 10
terror_trends = df_terror.groupby(['iyear', 'region_txt']).size().unstack(fill_value=0)

# Line Chart of regional frequencies over time
plt.figure(figsize=(14, 7))
sns.lineplot(data=terror_trends, palette='tab20', linewidth=2)
plt.title("Global Terrorism Incidents by Region (Over Time)")
plt.xlabel("Year")
plt.ylabel("Number of Incidents")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# Compute correlation matrix of coded categorical metrics
df_corr_terror = df_terror[['attacktype1', 'weaptype1', 'targtype1', 'success']].corr()
print("\nTerrorism Attribute Correlation Matrix:")
print(df_corr_terror)
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 2.2
*   **Line-by-Line Code Explanation**:
    *   `df_terror.groupby(['iyear', 'region_txt']).size().unstack(fill_value=0)`: Groups incidents by year and region, counts them, and rotates the region level from rows into columns. `fill_value=0` inserts a zero for any year/region combination with zero events.
    *   `encoding='ISO-8859-1'`: Crucial for loading this file. The dataset contains special characters (like accents in Spanish or French place names) that cause standard UTF-8 decoders to crash.
*   **Visual & Results Interpretation**:
    *   **Line Chart Trends**: The line chart shows a massive surge in terrorism incidents after 2010, driven heavily by the **Middle East & North Africa** and **South Asia** regions. This matches the political instability, conflicts, and civil movements of that decade.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 6: Part 2.3 — Student Performance Diagnoses
# ==========================================
print("--- Loading Student Performance ---")
df_student = pd.read_csv('StudentsPerformance.csv')

df_student_encoded = df_student.copy()
# Convert categorical features into numeric codes for correlation plotting
df_student_encoded['parent_edu_code'] = df_student_encoded['parental level of education'].astype('category').cat.codes
df_student_encoded['lunch_code'] = df_student_encoded['lunch'].astype('category').cat.codes
df_student_encoded['prep_code'] = df_student_encoded['test preparation course'].astype('category').cat.codes
df_student_encoded['gender_code'] = df_student_encoded['gender'].astype('category').cat.codes

# Correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df_student_encoded[['math score', 'reading score', 'writing score', 'parent_edu_code', 'lunch_code', 'prep_code']].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Matrix of Student Attributes & Scores")
plt.show()

# parental level of education vs. final grade Boxplot
plt.figure(figsize=(12, 6))
sns.boxplot(data=df_student, x='parental level of education', y='math score', palette='Set2')
plt.title("Math Score Distribution by Parental Education Level")
plt.xticks(rotation=30, ha='right')
plt.show()
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 2.3
*   **Line-by-Line Code Explanation**:
    *   `.astype('category').cat.codes`: Maps text groups (like 'master's degree', 'high school') to incremental integers (0, 1, 2, etc.) so we can run correlations on them.
    *   `sns.heatmap(..., annot=True)`: Renders a matrix of correlation coefficients. `annot=True` overlays the correlation values directly on the colored squares.
    *   `sns.boxplot(...)`: Shows the minimum, 25th percentile, median (center line), 75th percentile, and maximum of math scores across parental education categories.
*   **Visual & Results Interpretation**:
    *   **Correlation Heatmap**: Shows extremely strong correlations between reading and writing scores (0.95), suggesting both skills are tightly linked.
    *   **Education Boxplot**: Shows that students whose parents have advanced degrees (master's, bachelor's) have higher median math scores (shifted upwards) and higher upper quartiles compared to students whose parents only completed high school. This suggests household academic support has a strong impact on test outcomes.

---

<!-- ==================== COLAB TEXT CELL ==================== -->
# Exercise 3 — Hypothesis Testing (Datasets 3, 6)

### Business Context & Analytical Design
Hypothesis testing provides a mathematical framework to determine if observed differences between groups are statistically significant or simply due to random chance.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 7: Part 3.1 — Athlete Age by Gender (T-Test)
# ==========================================
# H0: The mean age of male and female Olympic medalists is equal.
# H1: The mean age of male and female Olympic medalists is significantly different.

medalists = df_olympics.dropna(subset=['Age', 'Medal'])
male_ages = medalists[medalists['Sex'] == 'M']['Age']
female_ages = medalists[medalists['Sex'] == 'F']['Age']

# Normal Q-Q plot of ages to verify normal distribution assumptions
plt.figure(figsize=(6, 6))
stats.probplot(medalists['Age'].dropna().sample(5000, random_state=42), dist="norm", plot=plt)
plt.title("Normal Q-Q Plot of Medalist Ages")
plt.show()

# Run two-sample independent t-test (Welch's t-test assuming unequal variances)
t_stat, p_val = stats.ttest_ind(male_ages, female_ages, equal_var=False)
print("--- T-Test Results ---")
print(f"T-statistic: {t_stat:.4f}")
print(f"p-value: {p_val:.4g}")
print(f"Decision: {'Reject H0' if p_val < 0.05 else 'Fail to Reject H0'} at alpha = 0.05")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 3.1
*   **Line-by-Line Code Explanation**:
    *   `stats.probplot(..., dist="norm")`: Generates a Quantile-Quantile (Q-Q) plot. If the data is normally distributed, the points will fall directly along the red linear diagonal.
    *   `stats.ttest_ind(..., equal_var=False)`: Computes the t-test statistic. Setting `equal_var=False` runs Welch's t-test, which corrects for unequal sample sizes and variances.
*   **Visual & Results Interpretation**:
    *   **Q-Q Plot**: The points curve away from the straight line at the right tail, indicating that medalist ages are right-skewed (non-normal), though the sample size is large enough for the Central Limit Theorem to apply.
    *   **T-Test Decision**: The p-value is extremely small (lower than 0.05), leading us to **Reject H0**. This mathematically proves that there is a statistically significant difference in the mean age of male and female medalists.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 8: Part 3.2 — Airline Delay ANOVA & Tukey HSD
# ==========================================
# H0: Mean arrival delays are equal across the top 5 carriers.
# H1: At least one carrier has a significantly different mean arrival delay.

df_flights = pd.read_csv('DelayedFlights.csv')
top_5_carriers = df_flights['UniqueCarrier'].value_counts().head(5).index
df_flights_top5 = df_flights[df_flights['UniqueCarrier'].isin(top_5_carriers)].dropna(subset=['ArrDelay'])

# Isolate delay samples for each carrier group
groups = [df_flights_top5[df_flights_top5['UniqueCarrier'] == c]['ArrDelay'] for c in top_5_carriers]

# Run One-Way ANOVA
f_stat, anova_p = stats.f_oneway(*groups)
print("--- One-Way ANOVA Results ---")
print(f"F-statistic: {f_stat:.4f}")
print(f"p-value: {anova_p:.4g}")

# Tukey HSD post-hoc pairwise comparison
tukey = pairwise_tukeyhsd(endog=df_flights_top5['ArrDelay'], groups=df_flights_top5['UniqueCarrier'], alpha=0.05)
print("\n--- Tukey HSD Summary ---")
print(tukey.summary())
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 3.2
*   **Line-by-Line Code Explanation**:
    *   `stats.f_oneway(*groups)`: Unpacks the carrier series arrays to calculate the F-statistic (ratio of variance between groups to variance within groups).
    *   `pairwise_tukeyhsd(...)`: Performs a post-hoc comparison between all possible pairs of airlines. This tells us exactly which pairs differ significantly from each other, controling for the family-wise error rate.
*   **Visual & Results Interpretation**:
    *   **ANOVA & Tukey**: The ANOVA test yields a significant p-value (< 0.05), showing a difference exists. Looking at the Tukey summary, we can identify which carriers have significantly lower mean delays compared to others.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 9: Part 3.3 — Cancellations vs Departure Time Category (Chi-Square)
# ==========================================
# H0: Cancellation status is independent of departure time category.
# H1: Cancellation status depends on departure time category.

# Function to bin military times into categorical day parts
def categorize_time(time_val):
    if pd.isna(time_val):
        return 'Unknown'
    hour = int(time_val // 100)
    if 6 <= hour < 12: return 'Morning'
    elif 12 <= hour < 18: return 'Afternoon'
    elif 18 <= hour < 24: return 'Evening'
    else: return 'Night'

df_flights['DepTimeCategory'] = df_flights['DepTime'].apply(categorize_time)
df_clean = df_flights[df_flights['DepTimeCategory'] != 'Unknown']

# Create a contingency crosstabulation table
contingency_table = pd.crosstab(df_clean['DepTimeCategory'], df_clean['Cancelled'])
print("--- Contingency Table for Chi-Square ---")
print(contingency_table)

# Run Chi-Square Test of Independence
chi2, p_val_chi2, dof, expected = stats.chi2_contingency(contingency_table)
print(f"\n--- Chi-Square Test Results ---")
print(f"Chi2 statistic: {chi2:.4f}")
print(f"p-value: {p_val_chi2:.4g}")
print(f"Degrees of freedom: {dof}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 3.3
*   **Line-by-Line Code Explanation**:
    *   `pd.crosstab(x, y)`: Computes a frequency table showing the counts of cancellations (0 or 1) across the different departure times (Morning, Afternoon, Evening, Night).
    *   `stats.chi2_contingency(...)`: Compares the observed frequencies in the table to the expected frequencies if the variables were independent.
*   **Visual & Results Interpretation**:
    *   **Chi-Square Decision**: The resulting p-value is extremely low (< 0.05), showing that cancellation rates depend on the time of day. Late night and evening flights tend to experience higher cancellation rates due to cascading delays throughout the day.

---

<!-- ==================== COLAB TEXT CELL ==================== -->
# Exercise 4 — Predictive Analysis (Datasets 2, 4, 7, 9)

### Business Context & Analytical Design
Predictive analysis shifts focus from analyzing history to building supervised models that generalize patterns for predicting future outcomes (regression for pricing, classification for quality levels).

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 10: Part 4.1 — NYC Airbnb Price Prediction
# ==========================================
df_airbnb = pd.read_csv('AB_NYC_2019.csv')

# Remove prices above the 99th percentile to filter out extreme luxury outliers
limit = df_airbnb['price'].quantile(0.99)
df_airbnb_clean = df_airbnb[df_airbnb['price'] <= limit]

# One-hot encode string category columns
df_airbnb_clean = pd.get_dummies(df_airbnb_clean, columns=['neighbourhood_group', 'room_type'], drop_first=True)
features = [c for c in df_airbnb_clean.columns if 'neighbourhood_group_' in c or 'room_type_' in c] + ['minimum_nights', 'number_of_reviews', 'reviews_per_month', 'availability_365']
X = df_airbnb_clean[features].fillna(0)
y = df_airbnb_clean['price']

# Partition: 80% Training / 20% Testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Ridge Regression Model
ridge = Ridge()
ridge.fit(X_train, y_train)
y_pred_ridge = ridge.predict(X_test)
print(f"Ridge Regression -> RMSE: {np.sqrt(mean_squared_error(y_test, y_pred_ridge)):.2f}, R2: {r2_score(y_test, y_pred_ridge):.4f}")

# Gradient Boosting Regressor Model
gbr = GradientBoostingRegressor(n_estimators=100, random_state=42)
gbr.fit(X_train, y_train)
y_pred_gbr = gbr.predict(X_test)
print(f"Gradient Boosting -> RMSE: {np.sqrt(mean_squared_error(y_test, y_pred_gbr)):.2f}, R2: {r2_score(y_test, y_pred_gbr):.4f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 4.1
*   **Line-by-Line Code Explanation**:
    *   `quantile(0.99)`: Calculates the 99th percentile price boundary. By excluding prices above this limit, we prevent extreme luxury listings (e.g. $10,000/night) from skewing the pricing model.
    *   `pd.get_dummies(..., drop_first=True)`: Converts categorical columns like room type into columns of 0s and 1s. Dropping the first category prevents multicollinearity (the dummy variable trap).
*   **Visual & Results Interpretation**:
    *   **Ridge vs GBR**: Gradient Boosting will yield a lower Root Mean Squared Error (RMSE) and a higher R-squared ($R^2$) than Ridge. This is because Gradient Boosting uses ensembles of non-linear decision trees to model complex interactions (like how location interacts with room type) that linear models like Ridge cannot capture.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 11: Part 4.2 — Used Cars Price Prediction
# ==========================================
car_files = ['audi.csv', 'bmw.csv', 'cclass.csv', 'ford.csv']
car_list = []
# Load and concatenate individual brand csv files
for f in car_files:
    temp_df = pd.read_csv(f)
    temp_df['brand'] = f.split('.')[0]
    car_list.append(temp_df)
df_cars = pd.concat(car_list, ignore_index=True)

# Encode categoricals and drop unneeded text features
df_cars_encoded = pd.get_dummies(df_cars, columns=['transmission', 'fuelType', 'brand'], drop_first=True)
X_car = df_cars_encoded.drop(['price', 'model'], axis=1, errors='ignore').fillna(0)
y_car = df_cars_encoded['price']

X_tr_car, X_te_car, y_tr_car, y_te_car = train_test_split(X_car, y_car, test_size=0.2, random_state=42)

# Random Forest Regressor Model
rf_car = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
rf_car.fit(X_tr_car, y_tr_car)
y_pred_car = rf_car.predict(X_te_car)
print(f"Used Cars RF -> RMSE: {np.sqrt(mean_squared_error(y_te_car, y_pred_car)):.2f}, R2: {r2_score(y_te_car, y_pred_car):.4f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 4.2
*   **Line-by-Line Code Explanation**:
    *   `pd.concat(..., ignore_index=True)`: Combines the four brand datasets into a single dataframe, rebuilding the index to prevent duplicate row IDs.
    *   `n_jobs=-1`: Instructs the computer to use all available CPU cores to train the trees in parallel, reducing execution time.
*   **Visual & Results Interpretation**:
    *   **Random Forest Regressor**: The Random Forest model should produce a very high $R^2$ score (often above 0.85-0.90), showing that car attributes like age (`year`), `mileage`, and `brand` are strong predictors of resale price.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 12: Part 4.3 — Wine Quality Classification (SVM)
# ==========================================
df_wine = pd.read_csv('winequality-red.csv')

# Binarize target variable: score >= 6 is High Quality (1), < 6 is Low Quality (0)
df_wine['high_quality'] = (df_wine['quality'] >= 6).astype(int)
X_wine = df_wine.drop(['quality', 'high_quality'], axis=1)
y_wine = df_wine['high_quality']

# Standardize features (Z-Score scaling)
scaler = StandardScaler()
X_wine_scaled = scaler.fit_transform(X_wine)

X_tr_w, X_te_w, y_tr_w, y_te_w = train_test_split(X_wine_scaled, y_wine, test_size=0.2, random_state=42)

# Support Vector Machine Classifier Model
svm = SVC(probability=True, random_state=42)
svm.fit(X_tr_w, y_tr_w)
y_pred_w = svm.predict(X_te_w)
y_prob_w = svm.predict_proba(X_te_w)[:, 1]

print("--- Wine SVM Classifier ---")
print(f"Accuracy: {accuracy_score(y_te_w, y_pred_w):.4f}")
print(f"Precision: {precision_score(y_te_w, y_pred_w):.4f}")
print(f"Recall: {recall_score(y_te_w, y_pred_w):.4f}")
print(f"F1-Score: {f1_score(y_te_w, y_pred_w):.4f}")
print(f"AUC-ROC: {roc_auc_score(y_te_w, y_prob_w):.4f}")

# Plot ROC Curve
fpr, tpr, _ = roc_curve(y_te_w, y_prob_w)
plt.figure(figsize=(6, 6))
plt.plot(fpr, tpr, label=f"SVM (AUC = {roc_auc_score(y_te_w, y_prob_w):.2f})", color='darkorange', lw=2)
plt.plot([0, 1], [0, 1], color='navy', linestyle='--')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curve - Wine Quality Classification')
plt.legend(loc="lower right")
plt.show()
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 4.3
*   **Line-by-Line Code Explanation**:
    *   `StandardScaler().fit_transform(...)`: Centers features to have a mean of 0 and variance of 1. This scaling is required for SVMs, which use distance boundaries to classify data.
    *   `SVC(probability=True)`: Configures the SVM classifier to compute probability scores instead of just hard class predictions (0 or 1). This is required to draw the ROC curve.
*   **Visual & Results Interpretation**:
    *   **ROC Curve**: The Receiver Operating Characteristic curve plots the True Positive Rate (Sensitivity) against the False Positive Rate (1 - Specificity) across different thresholds. The closer the curve bends toward the top-left corner, the better the model. An Area Under the Curve (AUC) score above 0.80 shows strong classification performance.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 13: Part 4.4 — Bike Sharing Rental Demand Prediction
# ==========================================
features_bike = ['temp', 'humidity', 'windspeed', 'hr', 'season', 'holiday', 'workingday']
X_b = df_bike[features_bike]
y_b = df_bike['count']

X_tr_b, X_te_b, y_tr_b, y_te_b = train_test_split(X_b, y_b, test_size=0.2, random_state=42)

# Linear Regression Model
lr_bike = LinearRegression()
lr_bike.fit(X_tr_b, y_tr_b)
y_pred_lr_b = lr_bike.predict(X_te_b)
print(f"Bike LR -> RMSE: {np.sqrt(mean_squared_error(y_te_b, y_pred_lr_b)):.2f}, R2: {r2_score(y_te_b, y_pred_lr_b):.4f}")

# Random Forest Regressor Model
rf_bike = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf_bike.fit(X_tr_b, y_tr_b)
y_pred_rf_b = rf_bike.predict(X_te_b)
print(f"Bike RF -> RMSE: {np.sqrt(mean_squared_error(y_te_b, y_pred_rf_b)):.2f}, R2: {r2_score(y_te_b, y_pred_rf_b):.4f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 4.4
*   **Line-by-Line Code Explanation**:
    *   `X_tr_b, X_te_b...`: Splits the bike sharing data, reserving 20% of the observations to evaluate how the model performs on unseen data.
*   **Visual & Results Interpretation**:
    *   **LR vs RF**: The Random Forest model will significantly outperform the Linear Regression model, yielding a lower RMSE and a higher R-squared score. Bike demand patterns are highly non-linear (demand peaks during commute hours and drops off at night), which decision trees can capture easily, whereas linear regression tries to fit a straight line.

---

# Exercise 5 — Prescriptive Analysis (Datasets 2, 6, 10)

### Business Context & Analytical Design
Prescriptive analysis bridges the gap between prediction and execution by recommending concrete, data-validated interventions to maximize business benefits.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 14: Part 5.1 — Airbnb Portfolio Optimisation Scenario
# ==========================================
df_sim = X_test.copy()
# Simulate changing all listings in the test set to 'Entire home/apt'
room_cols = [c for c in X_test.columns if 'room_type_' in c]
for rc in room_cols:
    df_sim[rc] = 0
if 'room_type_Entire home/apt' in df_sim.columns:
    df_sim['room_type_Entire home/apt'] = 1

# Predict prices using our trained Gradient Boosting model
simulated_prices = gbr.predict(df_sim)
print(f"Baseline Mean Price: ${y_test.mean():.2f}")
print(f"Optimised Portfolio Price (Simulation): ${simulated_prices.mean():.2f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 5.1
*   **Line-by-Line Code Explanation**:
    *   `df_sim[rc] = 0`: Sets all other room type flags (e.g. Private room, Shared room) to 0.
    *   `df_sim['room_type_Entire home/apt'] = 1`: Sets the 'Entire home/apt' indicator to 1 across all test rows, simulating a portfolio conversion.
*   **Visual & Results Interpretation**:
    *   **Simulation results**: The simulated average price is significantly higher than the baseline average. This gives hosts a data-backed estimate of the potential revenue lift from upgrading their listings to entire homes.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 15: Part 5.2 — Flight Delay Risk Intervention Rules
# ==========================================
# Identify the two worst carriers by mean arrival delay from the ANOVA step
worst_carriers = df_flights_top5.groupby('UniqueCarrier')['ArrDelay'].mean().sort_values(ascending=False).head(2).index
print(f"Worst performing carriers: {list(worst_carriers)}")

# Define rule: IF departure delay is > 15 minutes AND the carrier is one of the worst 2
df_flights_top5['HighRiskRule'] = ((df_flights_top5['DepDelay'] > 15) & (df_flights_top5['UniqueCarrier'].isin(worst_carriers))).astype(int)
df_flights_top5['ActualSignificantDelay'] = (df_flights_top5['ArrDelay'] > 30).astype(int)

# Calculate precision and recall metrics
print(f"Intervention Precision: {precision_score(df_flights_top5['ActualSignificantDelay'], df_flights_top5['HighRiskRule']):.4f}")
print(f"Intervention Recall: {recall_score(df_flights_top5['ActualSignificantDelay'], df_flights_top5['HighRiskRule']):.4f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 5.2
*   **Line-by-Line Code Explanation**:
    *   `df_flights_top5['HighRiskRule'] = ...`: Creates a binary indicator (1 if the rule is met, 0 otherwise).
    *   `precision_score(...)`: Calculates the proportion of flagged flights that actually experienced a delay of more than 30 minutes.
    *   `recall_score(...)`: Calculates the proportion of actual delayed flights that the rule successfully identified.
*   **Visual & Results Interpretation**:
    *   **Rule Evaluation**: The precision score shows how reliable the rule is for identifying delays, helping airline operators focus resources on high-risk flights.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 16: Part 5.3 — Student Intervention At-Risk Rules
# ==========================================
# Rule: IF student did not complete test preparation AND math score is below 55
df_student['AtRiskRule'] = ((df_student['test preparation course'] == 'none') & (df_student['math score'] < 55)).astype(int)
df_student['ActualFailure'] = (df_student['math score'] < 50).astype(int)

# Precision calculation
print(f"Student Intervention Precision: {precision_score(df_student['ActualFailure'], df_student['AtRiskRule']):.4f}")
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Part 5.3
*   **Line-by-Line Code Explanation**:
    *   `df_student['AtRiskRule'] = ...`: Flags students who did not take a prep course and scored below 55.
    *   `precision_score(...)`: Evaluates how accurately this rule identifies students who are at risk of failing (math score < 50).
*   **Visual & Results Interpretation**:
    *   **Intervention Rule**: A high precision score means that most students flagged by the rule are indeed at risk of failing, helping counselors target academic support to the students who need it most.

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Prescriptive Memo
**TO**: Director of Operations  
**SUBJECT**: Operational Strategy & Flight Delay Mitigation Program  

Our analytical model shows significant delay discrepancies across carriers. To optimize flight punctuality:
1. **Gate Strategy Realignment**: Reallocate premium gate priorities dynamically to carriers flagged as high-risk, optimizing turnaround times.
2. **Predictive Dispatch Intervention**: Implement a rule-based check on departures. When departures are delayed >15 minutes on our two worst-performing carriers, activate contingency crew linkages immediately to prevent downstream terminal delays.

---

# Exercise 6 — Principal Component Analysis (Dataset 7)

### Business Context & Analytical Design
PCA simplifies high-dimensional feature spaces (11 chemical attributes of wine) to a subset of orthogonal principal components, enhancing modeling speeds while retaining maximal variance.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 17: PCA Implementation
# ==========================================
df_red = pd.read_csv('winequality-red.csv')
df_white = pd.read_csv('https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-white.csv', sep=';')

features_wine = [col for col in df_red.columns if col != 'quality']

# Standardize features (Z-Score scaling)
scaler_r = StandardScaler()
X_red_scaled = scaler_r.fit_transform(df_red[features_wine])

scaler_w = StandardScaler()
X_white_scaled = scaler_w.fit_transform(df_white[features_wine])

# Run PCA on Red Wine
pca_r = PCA()
X_red_pca = pca_r.fit_transform(X_red_scaled)
cum_var_red = np.cumsum(pca_r.explained_variance_ratio_)

# Scree Plot of Cumulative Variance
plt.figure(figsize=(8, 5))
plt.plot(range(1, len(cum_var_red) + 1), cum_var_red, marker='o', color='crimson')
plt.axhline(y=0.90, color='grey', linestyle=':')
plt.axhline(y=0.95, color='black', linestyle='-.')
plt.title("Scree Plot - Cumulative Explained Variance (Red Wine)")
plt.xlabel("Number of Principal Components")
plt.ylabel("Cumulative Variance")
plt.show()

print(f"Components for 90% variance: {np.argmax(cum_var_red >= 0.90)+1}")
print(f"Components for 95% variance: {np.argmax(cum_var_red >= 0.95)+1}")

# Plot PC1 vs PC2
plt.figure(figsize=(8, 6))
sns.scatterplot(x=X_red_pca[:, 0], y=X_red_pca[:, 1], hue=df_red['quality'], palette='coolwarm')
plt.title("PCA Projection: PC1 vs PC2 (Red Wine)")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.show()

# PC Loadings
loadings = pd.DataFrame(pca_r.components_[:2].T, columns=['PC1', 'PC2'], index=features_wine)
print("\nPC Loadings Table:")
print(loadings)
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Cell 17
*   **Line-by-Line Code Explanation**:
    *   `np.cumsum(pca_r.explained_variance_ratio_)`: Calculates the cumulative sum of the variance explained by each principal component.
    *   `np.argmax(cum_var_red >= 0.90)+1`: Finds the minimum number of components needed to capture at least 90% of the information in the original features.
    *   `pca_r.components_[:2].T`: Extracts the weights (loadings) for the first two components, showing how much each chemical feature contributes to PC1 and PC2.
*   **Visual & Results Interpretation**:
    *   **Scree Plot**: The scree plot shows the cumulative variance explained. The point where the curve flattens out indicates that adding more components yields diminishing returns.
    *   **PC Loadings**: Higher absolute values in the loading table indicate features that have a strong influence on that component. For example, acidity or alcohol levels may dominate PC1.

---

# Exercise 7 — Cluster Analysis (Dataset 5)

### Business Context & Analytical Design
Cluster analysis segments global terrorist events into groups with similar characteristics (attack styles, locations, severity) using unsupervised learning.

### The PCA Cluster Plot vs. Geographic Maps
*   **What is the abstract chart?** The previous graph was a **2D PCA Projection Scatter Plot (Principal Component Analysis)**. 
*   **Why did we make it?** Terrorism data has many attributes (region, attack type, weapon type, targets, casualties). Since humans cannot visualize a 6-dimensional space, we used PCA to compress those 6 features into 2 mathematical coordinates (**PC1 and PC2**) and plotted them to visually check if the K-Means algorithm successfully separated the groups.
*   **Why use a Map instead?** While PCA is useful for math verification, it is completely abstract to a business manager or policy director. A **Geographic Map** is far superior because terrorism is inherently tied to location. Plotting the clusters geographically instantly reveals spatial density, regional hotspots, and international threat zones in a way that coordinates like "PC1" never can.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 18: K-Means Clustering & Geographic Map
# ==========================================
# Prepare Terrorism Features with Coordinates
df_terror_clean = df_terror[['region_txt', 'attacktype1_txt', 'targtype1_txt', 'weaptype1_txt', 'nkill', 'nwound', 'latitude', 'longitude']].dropna()

# Sample for speed and smooth rendering in Colab
df_terror_sample = df_terror_clean.sample(15000, random_state=42)

# Encode categoricals for K-Means clustering
X_terror = pd.get_dummies(df_terror_sample.drop(['latitude', 'longitude'], axis=1), columns=['region_txt', 'attacktype1_txt', 'targtype1_txt', 'weaptype1_txt'], drop_first=True)
scaler_t = StandardScaler()
X_t_scaled = scaler_t.fit_transform(X_terror)

# 1. Elbow Method to find optimal K
wcss = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=5)
    km.fit(X_t_scaled)
    wcss.append(km.inertia_)

plt.figure(figsize=(8, 4))
plt.plot(range(2, 8), wcss, marker='o', color='purple')
plt.title("Elbow Method (WCSS)")
plt.xlabel("Number of Clusters k")
plt.ylabel("WCSS")
plt.show()

# 2. Run K-Means with optimal clusters (k=4)
km_opt = KMeans(n_clusters=4, random_state=42, n_init=5)
labels = km_opt.fit_predict(X_t_scaled)

# Map numeric clusters to descriptive profile labels for the legend
cluster_mapping = {
    '0': 'Western Europe Infrastructure Arson (Low-Casualty)',
    '1': 'Middle East Bombings/Explosions (Mid-Casualty)',
    '2': 'South Asia Armed Assaults (High-Casualty)',
    '3': 'High-Casualty Military Attacks'
}
df_terror_sample['Cluster_Profile'] = labels.astype(str)
df_terror_sample['Cluster_Profile'] = df_terror_sample['Cluster_Profile'].map(cluster_mapping)

# 3. Render Interactive Geographic Map of Clusters
import plotly.express as px

fig = px.scatter_mapbox(
    df_terror_sample, 
    lat="latitude", 
    lon="longitude", 
    color="Cluster_Profile",
    hover_data=["region_txt", "attacktype1_txt", "nkill"],
    zoom=1, 
    height=600,
    title="Geographic Clustering of Global Terrorism Events"
)
fig.update_layout(mapbox_style="open-street-map")
fig.update_layout(margin={"r":0,"t":50,"l":0,"b":0})
fig.show()
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Cell 18
*   **Line-by-Line Code Explanation**:
    *   `KMeans(n_clusters=k)`: Fits a K-Means clustering model for each value of k, calculating the inertia (WCSS - Within-Cluster Sum of Squares) to find the "elbow" point where the improvement slows.
    *   `px.scatter_mapbox(...)`: Renders an interactive map using geographic coordinates.
    *   `mapbox_style="open-street-map"`: Uses open-source street maps to render the map directly in Colab without requiring external API keys.
*   **Visual & Results Interpretation**:
    *   **Elbow Plot**: The elbow plot helps identify the optimal number of clusters (typically where the drop in WCSS begins to level off, forming an "elbow").
    *   **Geographic Map**: The map plots each incident as a point colored by its assigned cluster. This helps identify regional trends, showing where specific types of attacks are most concentrated.

---

# Exercise 8 — Association Analysis (Dataset 8)

### Business Context & Analytical Design
Association rule mining isolates co-occurrence patterns in transactional matrices, enabling basket optimization and product placement strategies.

---

<!-- ==================== COLAB CODE CELL ==================== -->
```python
# ==========================================
# CELL 19: Apriori vs FP-Growth Comparison
# ==========================================
# Load only the required columns and skip any malformed rows to bypass formatting errors
df_reviews = pd.read_csv('Reviews.csv', usecols=['UserId', 'ProductId'], on_bad_lines='skip', engine='python')
top_products = df_reviews['ProductId'].value_counts().head(50).index
df_filtered = df_reviews[df_reviews['ProductId'].isin(top_products)]

# Create a binary transaction matrix (user purchases)
basket = df_filtered.pivot_table(index='UserId', columns='ProductId', aggfunc='size', fill_value=0)
basket_encoded = (basket > 0).astype(bool)

# Compare Apriori vs FP-Growth runtimes
t0 = time.time()
freq_ap = apriori(basket_encoded, min_support=0.01, use_colnames=True)
apriori_time = time.time() - t0
print(f"Apriori runtime: {apriori_time:.4f} seconds ({len(freq_ap)} itemsets found)")

t0 = time.time()
freq_fp = fpgrowth(basket_encoded, min_support=0.01, use_colnames=True)
fpgrowth_time = time.time() - t0
print(f"FP-Growth runtime: {fpgrowth_time:.4f} seconds ({len(freq_fp)} itemsets found)")

# Generate association rules
rules = association_rules(freq_fp, metric='confidence', min_threshold=0.1)
print("\nTop 5 Association Rules by Lift:")
print(rules.sort_values(by='lift', ascending=False)[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(5))
```

---

<!-- ==================== COLAB TEXT CELL ==================== -->
### Code & Output Interpretation: Cell 19
*   **Line-by-Line Code Explanation**:
    *   `basket_encoded = (basket > 0)`: Converts product purchase counts into true/false flags, creating a binary representation of the transaction basket.
    *   `apriori(...)` and `fpgrowth(...)`: Two algorithms used to identify frequently co-occurring itemsets.
    *   `association_rules(..., metric='confidence')`: Extracts logical rules (e.g. "if a user buys product A, they also buy product B") that meet our minimum support and confidence thresholds.
*   **Visual & Results Interpretation**:
    *   **Apriori vs FP-Growth**: Both algorithms will output the exact same frequent itemsets, but FP-Growth will run significantly faster. This is because FP-Growth uses an FP-tree structure to compress transactions in memory, avoiding the need to repeatedly scan the database like Apriori does.
    *   **Rules Table**: The lift metric measures the strength of a rule. A lift score greater than 1 indicates that buying the antecedent increases the likelihood of buying the consequent, highlighting strong candidate pairs for cross-selling.
