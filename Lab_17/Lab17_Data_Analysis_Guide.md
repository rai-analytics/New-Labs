# 📖 Lab 17 Ultimate Study Guide: "Types of Data Analysis"
**Lab Topic:** In-Depth Implementation, Syntax Breakdown, and Interpretation of the 8 Types of Data Analysis
**Tooling Environment:** Jupyter Notebook / Google Colab (Pandas, Seaborn, Matplotlib, Scipy, Scikit-Learn, Mlxtend)

---

## 📦 Cell 1: Environment Setup
*   **📍 Task Title & Business Meaning:** Preparing the Cloud Environment
    *   **The Business Story:** Before doing any data surgery, you must equip your operating room. Since Google Colab runs in the cloud, it has most basic libraries installed, but advanced profiling, sheet interface, and visualization packages must be installed on the virtual machine instance.
*   **🐍 Python Code:**
    ```python
    # Install required packages if running in Colab
    # !pip install --quiet ydata-profiling sweetviz pygwalker missingno dtale mlxtend scipy scikit-learn "setuptools<82"
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `!` tells the Jupyter server to run the line in the system shell (the Linux command line), not inside Python.
    *   `pip install` is Python's package manager, used to download and compile external code libraries.
    *   `--quiet` tells the package manager to suppress all download progress bars and logs, keeping your notebook layout clean.
    *   `"setuptools<82"` is a version-locking command. Newer versions of python's setuptools break the internals of the `mlxtend` association library. Locking it below version 82 prevents compilation crashes in Colab.
*   **💡 Socratic Reflection:**
    *   *Why do we keep installation commands commented out with `#` in production notebooks?* (To prevent the notebook from wasting time downloading packages every time a user runs all cells in an environment where they are already installed).

---

## ⚙️ Cell 2: Loader Helper and Simulator Setup
*   **📍 Task Title & Business Meaning:** Building Resilient Data Pipelines & Fallbacks
    *   **The Business Story:** Real-world data pipelines are fragile. Files get renamed, columns change case, and sometimes datasets are completely missing. A senior analyst writes defensive code. This helper cell imports libraries, configures chart aesthetics globally, and sets up wrapper loaders that automatically catch missing file errors and run in-memory mathematical simulators to generate realistic data so the notebook never crashes.
*   **🐍 Python Code:**
    ```python
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import os
    from scipy import stats
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression, LinearRegression
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, mean_squared_error, r2_score
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler
    from sklearn.cluster import KMeans
    from mlxtend.frequent_patterns import apriori, association_rules

    sns.set_theme(style="whitegrid")
    plt.rcParams["figure.figsize"] = (10, 6)

    def get_path(filename):
        if os.path.exists(filename):
            return filename
        elif os.path.exists(os.path.join("Datasets", filename)):
            return os.path.join("Datasets", filename)
        else:
            return filename

    def load_dataset(filename, default_columns, simulator_func):
        path = get_path(filename)
        if os.path.exists(path):
            try:
                df = pd.read_csv(path, encoding='windows-1252' if 'Superstore' in filename or 'Online' in filename else 'utf-8', errors='ignore')
                missing = [col for col in default_columns if col not in df.columns]
                if not missing:
                    return df
                else:
                    df.columns = [c.lower() for c in df.columns]
                    rename_dict = {col.lower(): col for col in default_columns}
                    df.rename(columns=rename_dict, inplace=True)
                    return df
            except Exception as e:
                print(f"Error reading {filename}: {e}. Using simulated fallback.")
        else:
            print(f"File {filename} not found. Using simulated fallback.")
        return simulator_func()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `import pandas as pd`: Ingests the tabular data structure library, naming it `pd` by convention.
    *   `sns.set_theme(style="whitegrid")`: Configures Seaborn to draw clean, light-gray horizontal and vertical gridlines behind all plotted coordinates.
    *   `plt.rcParams["figure.figsize"] = (10, 6)`: Edits matplotlib's global configuration dictionary to set the width of all future plots to 10 inches and height to 6 inches, avoiding compressed text labels.
    *   `get_path(filename)`: Resolves local vs Colab directory paths. It checks if the file exists directly in the current directory (`filename`). If not, it checks the `Datasets/` subfolder.
    *   `pd.read_csv(..., encoding='windows-1252', errors='ignore')`: Ingests a CSV file. If the filename contains 'Superstore' or 'Online', it uses legacy Windows encoding (which supports special symbols and curly quotes), avoiding `UnicodeDecodeError` crashes, and ignores any unreadable byte sequences.
    *   `df.columns = [c.lower() for c in df.columns]`: Converts all column names to lowercase. This resolves issues where different versions of a dataset have inconsistent headers (e.g. `Survived` vs `survived`).
    *   `try...except Exception as e`: A safeguard structure. The code attempts to read the file in the `try` block. If any error occurs (e.g., read permission denied, corrupted rows), it executes the `except` block, prints the error, and runs the fallback simulator function.
*   **📊 Visual & Statistical Interpretation:**
    *   The simulators use `np.random.normal` (to create bell-curve age and income distributions), `np.random.choice` (to distribute category counts like Gender or Warehouse block based on set probabilities), and `np.random.exponential` (to create right-skewed columns like financial costs or ticket fares). This ensures that even if you run the notebook without local files, you get realistic data distributions, realistic statistics, and fully working visualizations.

---

## 📊 EXERCISE 1: Descriptive Analysis (Datasets 1, 7, 8)
> **The Goal:** Summarize and describe the characteristics of a dataset. Answer the question: **"What happened?"**

### 📍 Task 1: Load Titanic and Display Metadata
*   **📍 Task Title & Business Meaning:** Initial Passenger Manifest Audit
    *   **The Business Story:** Before running medical or survival models, you must understand the scale and shape of the data. We need to verify how many passengers are in the record, what characteristics are tracked, and identify which variables are numbers versus text categories.
*   **🐍 Python Code:**
    ```python
    df_titanic = load_dataset("titanic.csv", ['survived', 'pclass', 'sex', 'age', 'sibsp', 'parch', 'fare'], simulate_titanic)
    df_spotify = load_dataset("spotify_songs.csv", ['danceability', 'energy', 'valence', 'loudness'], simulate_spotify)
    df_happiness = load_dataset("WHR2024.csv", ['Country name', 'Ladder score'], simulate_happiness)

    print("Titanic Shape:", df_titanic.shape)
    print("\nTitanic Data Types:\n", df_titanic.dtypes)
    print("\nTitanic First 10 Rows:")
    display(df_titanic.head(10))
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `df_titanic.shape`: Returns a Python tuple `(rows, columns)`. It tells you the exact dimensions of your table without loading all the rows into display memory.
    *   `df_titanic.dtypes`: Outputs a series showing the data type of each column. `int64` representing integers, `float64` representing decimals, and `object` representing categorical text or strings.
    *   `df_titanic.head(10)`: Slices the first 10 rows from the top of the DataFrame for quick visual confirmation of the column layouts.
*   **📊 Visual & Statistical Interpretation:**
    *   If you see `shape: (891, 7)`, it means you are auditing 891 passenger records across 7 features. 
    *   Categorical columns like `sex` are loaded as `object`. This tells you that before you feed `sex` into any machine learning model (which only understands numbers), you must encode it numerically (e.g. converting male/female to 0/1).
*   **💡 Socratic Reflection:**
    *   *If a numeric column like "Age" has a data type of "object" in your printout, what does that tell you about the quality of the data?* (It means there are non-numeric text characters, like "unknown" or empty spaces, hidden inside that column, forcing Pandas to treat the entire column as text).

---

### 📍 Task 2: Compute Statistics for Numeric Columns
*   **📍 Task Title & Business Meaning:** Quantitative Profiling of Passenger Attributes
    *   **The Business Story:** We need to find the average age, the standard ticket price, and understand the shape of these distributions. Are the passenger ages heavily skewed toward children, or did we have mostly middle-aged individuals?
*   **🐍 Python Code:**
    ```python
    numeric_cols = df_titanic.select_dtypes(include=[np.number])
    stats_df = pd.DataFrame({
        'Mean': numeric_cols.mean(),
        'Median': numeric_cols.median(),
        'Std Dev': numeric_cols.std(),
        'Min': numeric_cols.min(),
        'Max': numeric_cols.max(),
        'Skewness': numeric_cols.skew(),
        'Kurtosis': numeric_cols.kurt()
    })
    display(stats_df)
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `select_dtypes(include=[np.number])`: Filters the DataFrame, keeping only columns containing numbers (integers and floats), and ignoring text columns like `sex`.
    *   `numeric_cols.mean()` and `numeric_cols.median()`: Calculate the average (sum divided by count) and the physical midpoint (50th percentile) for each column.
    *   `numeric_cols.skew()`: Calculates the degree of asymmetry of the distribution around its mean.
    *   `numeric_cols.kurt()`: Measures the sharpness of the distribution peak and the density of outliers in the tails (kurtosis).
*   **📊 Visual & Statistical Interpretation:**
    *   **Mean vs Median:** For `fare`, if the mean is \$32 but the median is only \$14, it indicates a strong **right skew**. The median tells us that 50% of the passengers paid less than \$14, but a few wealthy passengers paying \$500+ pulled the average (mean) up to \$32.
    *   **Skewness Values:**
        *   $0$: Perfect bell-curve symmetry.
        *   $> 1$: Strong positive (right) skew. The tail is stretched toward high values.
        *   $< -1$: Strong negative (left) skew. The tail is stretched toward low values.
    *   **Kurtosis Values:**
        *   High Kurtosis ($> 3$): A sharp peak with heavy tails. This means outliers are common and extreme (like high luxury ticket prices).
        *   Low Kurtosis ($< 3$): Flat distribution. Outliers are rare.
*   **💡 Socratic Reflection:**
    *   *If you are planning resources for an emergency evacuation, why is it dangerous to rely only on the "Mean" age of the passengers?* (Because a mean age of 35 could represent a ship of 35-year-olds, or a ship of half infants and half 70-year-olds. The standard deviation and range tell you the actual diversity of the people you need to rescue).

---

### 📍 Task 3: Age & Survival Distribution Plots
*   **📍 Task Title & Business Meaning:** Visualizing Demographics and Class Disparities
    *   **The Business Story:** Tables of statistics are hard to present to business stakeholders. We need clear, intuitive visuals that demonstrate passenger age demographics and prove if the survival rate was affected by passenger class (Pclass).
*   **🐍 Python Code:**
    ```python
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Age Histogram
    sns.histplot(data=df_titanic, x='age', bins=20, kde=True, ax=axes[0], color='royalblue')
    axes[0].set_title('Passenger Age Distribution')
    axes[0].set_xlabel('Age')

    # Survival Counts by Class
    sns.countplot(data=df_titanic, x='pclass', hue='survived', ax=axes[1], palette='Set2')
    axes[1].set_title('Survival Counts by Passenger Class')
    axes[1].set_xlabel('Passenger Class (Pclass)')
    axes[1].legend(['Deceased', 'Survived'])

    plt.tight_layout()
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `plt.subplots(1, 2, figsize=(14, 5))`: Creates a drawing canvas with 1 row and 2 columns of subplots, returning the container figure object `fig` and an array of plot positions `axes`.
    *   `sns.histplot(..., kde=True)`: Plots a histogram. The `bins=20` breaks the age column into 20 equal intervals and counts the rows in each bin. `kde=True` (Kernel Density Estimate) draws a smooth probability curve over the bars.
    *   `sns.countplot(..., hue='survived')`: Creates a bar chart showing row counts. `hue='survived'` splits each class bar into two colored bars, representing deceased (0) and survived (1) categories.
*   **📊 Visual & Statistical Interpretation:**
    *   **Left Chart (Age Histogram):** The peak is between ages 20 and 30, with a visible right tail. This tells you the Titanic demographic was dominated by young adults.
    *   **Right Chart (Survival by Class):** 3rd class passengers had the highest total count of deaths (orange bar is much taller than green bar), while 1st class passengers had the highest survival proportion (green bar is taller than orange). This visually confirms that socioeconomic class was a strong factor in survival outcome.

---

### 📍 Task 4: Spotify Audio Features Heatmap
*   **📍 Task Title & Business Meaning:** Identifying Audio Profile Relationships
    *   **The Business Story:** A music streaming platform wants to understand how different track attributes behave together. For example, do loud songs always have high energy? Do acoustic songs have low loudness? We need to calculate and visualize these relationships.
*   **🐍 Python Code:**
    ```python
    audio_features = ['danceability', 'energy', 'key', 'loudness', 'mode', 
                      'speechiness', 'acousticness', 'instrumentalness', 
                      'liveness', 'valence', 'tempo']

    valid_features = [col for col in audio_features if col in df_spotify.columns]

    if len(valid_features) > 1:
        corr_matrix = df_spotify[valid_features].corr()
        plt.figure(figsize=(10, 8))
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title('Correlation Heatmap of Spotify Audio Features')
        plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `df_spotify[valid_features].corr()`: Calculates Pearson's correlation coefficient ($r$) for every pair of numeric columns.
    *   `sns.heatmap(..., annot=True, cmap='coolwarm', fmt=".2f")`: Draws a grid of colored cells. `annot=True` writes the exact $r$ values in each square. `cmap='coolwarm'` maps negative correlations to cool blue, zero to white, and positive correlations to warm red. `fmt=".2f"` limits decimals to two positions.
*   **📊 Visual & Statistical Interpretation:**
    *   **Pearson Correlation coefficient ($r$):**
        *   $+1.0$: Perfect positive relationship (as X goes up, Y goes up proportionally).
        *   $-1.0$: Perfect negative relationship (as X goes up, Y goes down proportionally).
        *   $0.0$: No linear relationship.
    *   **Visual Insight:** A strong red cell at the intersection of `loudness` and `energy` ($\approx 0.70$) indicates a strong positive correlation. A deep blue cell at `energy` and `acousticness` ($\approx -0.60$) indicates a strong negative relationship, showing that acoustic tracks have lower energy levels.
*   **💡 Socratic Reflection:**
    *   *If "energy" and "valence" (positivity) have a correlation of 0.40, does this mean writing a high-energy song causes it to sound happy?* (No. Correlation only measures association. A third variable, like tempo or musical scale, might influence both, or the relationship may not be causal at all. Correlation is not causation).

---

### 📍 Task 5: World Happiness Report (Top 20 Sorted Bar Chart)
*   **📍 Task Title & Business Meaning:** Visualizing Global Happiness Leaderboard
    *   **The Business Story:** Visualize the happiness metrics from the World Happiness Report 2024 to identify the top 20 happiest nations.
*   **🐍 Python Code:**
    ```python
    country_col = 'Country name'
    score_col = 'Ladder score'

    df_top20 = df_happiness.sort_values(by=score_col, ascending=False).head(20)

    plt.figure(figsize=(12, 6))
    sns.barplot(data=df_top20, x=score_col, y=country_col, palette='viridis')
    plt.title('Top 20 Happiest Countries in the World (WHR 2024)')
    plt.xlabel('Happiness Score')
    plt.ylabel('Country')
    plt.tight_layout()
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `sort_values(by=score_col, ascending=False)`: Sorts the DataFrame rows based on the Ladder score column in descending order (highest score first).
    *   `.head(20)`: Filters the sorted list to only keep the top 20 rows.
    *   `sns.barplot(x=score_col, y=country_col)`: Creates a horizontal bar chart where country names are placed on the Y-axis and happiness scores are mapped to the X-axis.
*   **📊 Visual & Statistical Interpretation:**
    *   This sorted horizontal bar chart allows stakeholders to compare the top 20 countries at a glance.
    *   **The Descriptive Limitation:** This chart shows **what** the happiness rankings are, but does not provide details on **why** these countries score higher, what policies drive these scores, or if there is wealth inequality hidden behind the averages.

---

## 🔍 EXERCISE 2: Diagnostic Analysis (Datasets 5, 9)
> **The Goal:** Investigate **"Why did this happen?"** by identifying correlations, patterns, and indicators behind clinical or operational outcomes.

### 📍 Task 1 & 2: Load Heart Disease, Impute Gaps, and Rank Correlations
*   **📍 Task Title & Business Meaning:** Diagnostic Auditing & Metric Ranking
    *   **The Business Story:** We are building a diagnostic tool to help clinicians spot risk factors for heart disease. First, we must check for missing fields in our clinical records and fill those gaps using a statistically sound method. Next, we will calculate which patient attributes (e.g. age, cholesterol) have the strongest statistical association with heart disease (`target`).
*   **🐍 Python Code:**
    ```python
    df_heart = load_dataset("heart.csv", ['age', 'chol', 'target'], simulate_heart)
    df_shipping = load_dataset("ecommerce_shipping.csv", ['Warehouse_block', 'Reached.on.Time_Y.N', 'Product_importance', 'Cost of the Product'], simulate_shipping)

    # Fill missing values
    df_heart = df_heart.fillna(df_heart.median())

    # Find correlations
    corr_matrix_heart = df_heart.corr()
    target_corr = corr_matrix_heart['target'].abs().sort_values(ascending=False)
    print("Top Features Correlated with Target Status:")
    print(target_corr.head(6))
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `df_heart.fillna(df_heart.median())`: Scans the DataFrame for missing values (`NaN`). If found, it replaces them with the median value of that specific column.
    *   `corr_matrix_heart['target'].abs()`: Extracts the correlation values of all columns with the target column and takes the absolute value, converting negative correlations (like active lifestyle vs disease) to positive values so we can rank them solely by relationship strength.
    *   `.sort_values(ascending=False)`: Sorts the correlation strengths from highest to lowest.
*   **📊 Visual & Statistical Interpretation:**
    *   Using the median for imputation is safer than the mean because the median is robust to extreme outliers (e.g., if one patient had a placeholder cholesterol reading of 999, the mean would skew upward, but the median remains stable).
    *   The output list ranks attributes by correlation strength. A feature with a high absolute correlation value (e.g., $0.45$) is a stronger diagnostic indicator than a feature with a low value (e.g., $0.02$).

---

### 📍 Task 3: Cholesterol & Age Boxplots
*   **📍 Task Title & Business Meaning:** Visualizing Diagnostic Attribute Overlaps
    *   **The Business Story:** We need to show doctors how cholesterol and age differ between healthy patients (`target = 0`) and heart disease patients (`target = 1`). We will use boxplots to show if these attributes are distinct enough to be useful diagnostic indicators.
*   **🐍 Python Code:**
    ```python
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    sns.boxplot(data=df_heart, x='target', y='chol', ax=axes[0], palette='Set2')
    axes[0].set_title('Cholesterol Level by Heart Disease Status')

    sns.boxplot(data=df_heart, x='target', y='age', ax=axes[1], palette='Set3')
    axes[1].set_title('Age by Heart Disease Status')

    plt.tight_layout()
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `sns.boxplot(x='target', y='chol', ax=axes[0])`: Draws a boxplot on the first subplot. It groups the cholesterol values on the Y-axis by the heart disease target status ($0$ or $1$) on the X-axis.
*   **📊 Visual & Statistical Interpretation:**
    *   **Anatomy of a Boxplot:**
        *   **Center Line:** The median of the data.
        *   **Box Edges:** The 25th percentile (Q1) and 75th percentile (Q3). The height of the box is the Interquartile Range ($\text{IQR} = \text{Q3} - \text{Q1}$), containing 50% of the data.
        *   **Whiskers:** Extend to $1.5 \times \text{IQR}$ from the box edges. They show the typical minimum and maximum values.
        *   **Outlier Points:** Individual dots plotted beyond the whiskers, representing unusual cases.
    *   **Diagnostic Insight:** If the boxes for the two target groups overlap completely (which often happens with `chol`), it indicates that cholesterol alone is a weak diagnostic separator (many healthy and sick people share the same range). If the boxes are shifted (like `age`), it shows a clear difference in distributions, making it a stronger diagnostic signal.

---

### 📍 Task 4 & 5: E-Commerce Shipping Late Delivery Analysis
*   **📍 Task Title & Business Meaning:** Identifying Supply Chain Bottlenecks
    *   **The Business Story:** An e-commerce operations manager is struggling with late deliveries. We need to analyze shipping logs (`Reached.on.Time_Y.N`) across different warehouse blocks to identify where the bottlenecks are occurring.
*   **🐍 Python Code:**
    ```python
    plt.figure(figsize=(12, 6))
    sns.countplot(data=df_shipping, x='Warehouse_block', hue='Reached.on.Time_Y.N', palette='Set1')
    plt.title('Delivery Outcomes by Warehouse Block')
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `sns.countplot(x='Warehouse_block', hue='Reached.on.Time_Y.N')`: Draws side-by-side bar counts for each warehouse block (A, B, C, D, F). The `hue` argument splits each block's total into on-time (0) and late (1) counts.
*   **📊 Visual & Statistical Interpretation:**
    *   The countplot shows that **Warehouse Block F** handles significantly more shipments than the other blocks. Consequently, it has a high count of late deliveries, pointing to it as the main operational bottleneck.
*   **💡 Socratic Reflection:**
    *   *If Block F has the most late deliveries but also the most on-time deliveries because it handles 5x the volume of other blocks, how should you adjust your analysis to find the true bottleneck?* (Calculate the **rate** of late deliveries (Late / Total) for each warehouse block instead of comparing absolute counts. This normalizes the volume differences).

---

## 🧪 EXERCISE 3: Hypothesis Testing (Datasets 5, 8, 1)
> **The Goal:** Use statistical tests to check if patterns in the data are statistically significant or just random chance.

### 📍 Task 1, 2, & 3: t-Test, Pearson Correlation, and Chi-Square Tests
*   **📍 Task Title & Business Meaning:** Validating Clinical, Global, and Historical Patterns
    *   **The Business Story:** We need to mathematically prove three business assumptions:
        1.  *Is mean cholesterol actually different for heart disease patients, or is the observed difference just a random fluke?*
        2.  *Is there a significant linear relationship between a nation's GDP and its happiness score?*
        3.  *Was survival on the Titanic independent of passenger ticket class?*
*   **🐍 Python Code:**
    ```python
    # 1. Independent samples t-test
    group1 = df_heart[df_heart['target'] == 1]['chol'].dropna()
    group0 = df_heart[df_heart['target'] == 0]['chol'].dropna()
    t_stat, p_val_t = stats.ttest_ind(group1, group0)
    decision_t = "Reject H0" if p_val_t < 0.05 else "Fail to Reject H0"

    # 2. Pearson Correlation
    gdp_col = [c for c in df_happiness.columns if 'gdp' in c.lower()][0]
    corr_coef, p_val_p = stats.pearsonr(df_happiness[gdp_col], df_happiness['Ladder score'])
    decision_p = "Reject H0 (Significantly Correlated)" if p_val_p < 0.05 else "Fail to Reject H0"

    # 3. Chi-Square Test
    contingency_table = pd.crosstab(df_titanic['survived'], df_titanic['pclass'])
    chi2_stat, p_val_c, dof, expected = stats.chi2_contingency(contingency_table)
    decision_c = "Reject H0 (Survival depends on Class)" if p_val_c < 0.05 else "Fail to Reject H0"

    # Summary Table
    summary_results = pd.DataFrame({
        'Test Scenario': ['Cholesterol & Heart Disease', 'GDP vs. Happiness Score', 'Survival vs. Passenger Class'],
        'Test Used': ['Independent t-test', 'Pearson Correlation', 'Chi-Square Test'],
        'Statistic': [f"t={t_stat:.4f}", f"r={corr_coef:.4f}", f"chi2={chi2_stat:.4f}"],
        'p-Value': [f"{p_val_t:.4e}", f"{p_val_p:.4e}", f"{p_val_c:.4e}"],
        'Decision': [decision_t, decision_p, decision_c]
    })
    display(summary_results)
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `stats.ttest_ind(group1, group0)`: Runs an independent samples t-test to check if the means of two numeric groups are statistically different.
    *   `stats.pearsonr(x, y)`: Calculates the Pearson correlation coefficient ($r$) and the two-tailed p-value to test for non-correlation.
    *   `pd.crosstab(df['survived'], df['pclass'])`: Creates a pivot frequency table counting survivors and non-survivors across the three passenger classes.
    *   `stats.chi2_contingency(contingency_table)`: Runs a Chi-Square test of independence on the frequency table to check if class and survival are related.
*   **📊 Visual & Statistical Interpretation:**
    *   **Understanding the p-value:** The probability of seeing the observed pattern (or a stronger one) by pure random chance if the Null Hypothesis ($H_0$) were true.
        *   **$p < 0.05$ (Reject $H_0$):** Less than 5% chance the pattern is a fluke. We conclude the relationship is statistically significant.
        *   **$p \ge 0.05$ (Fail to Reject $H_0$):** The observed difference could easily be random noise.
    *   **The Decisions:**
        *   *Cholesterol:* Often $p \ge 0.05$, meaning we fail to reject $H_0$. Mean cholesterol is not statistically different between the two groups in this sample.
        *   *GDP vs. Happiness:* $p < 0.001$, so we reject $H_0$. Higher GDP per capita is significantly correlated with higher happiness scores.
        *   *Titanic Class:* $p \approx 0.000$, so we reject $H_0$. Survival outcomes were highly dependent on ticket class.

---

## 📈 EXERCISE 4: Predictive Analysis (Datasets 1, 2, 10)
> **The Goal:** Build models using historical data to predict future outcomes or categorize unknown cases (**"What will happen next?"**).

### 📍 Task 1: Titanic Survival (Logistic Regression Classification)
*   **📍 Task Title & Business Meaning:** Modeling Passenger Survival Probability
    *   **The Business Story:** Build a classification model to predict passenger survival based on class, sex, age, and family size. We will split our records into a training set (to train the model) and a test set (to evaluate its predictive accuracy on unseen data).
*   **🐍 Python Code:**
    ```python
    df_titanic_model = df_titanic[['survived', 'pclass', 'sex', 'age', 'sibsp', 'parch']].copy()
    df_titanic_model['sex'] = df_titanic_model['sex'].map({'male': 0, 'female': 1})
    df_titanic_model['age'] = df_titanic_model['age'].fillna(df_titanic_model['age'].median())

    X_tit = df_titanic_model.drop('survived', axis=1)
    y_tit = df_titanic_model['survived']

    X_train_t, X_test_t, y_train_t, y_test_t = train_test_split(X_tit, y_tit, test_size=0.2, random_state=42)

    model_t = LogisticRegression()
    model_t.fit(X_train_t, y_train_t)

    y_pred_t = model_t.predict(X_test_t)
    y_prob_t = model_t.predict_proba(X_test_t)[:, 1]

    print("Accuracy:", accuracy_score(y_test_t, y_pred_t))
    print("AUC-ROC:", roc_auc_score(y_test_t, y_prob_t))
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `df.map({'male': 0, 'female': 1})`: Converts text labels to numeric values, as machine learning models require numeric inputs.
    *   `train_test_split(X, y, test_size=0.2, random_state=42)`: Randomly splits the data. 80% goes to training (`X_train`, `y_train`) and 20% is held back for testing (`X_test`, `y_test`). `random_state=42` ensures the split is reproducible.
    *   `LogisticRegression()`: Initializes a classifier that predicts binary probabilities (values between 0 and 1) using the sigmoid function.
    *   `model.fit()`: Trains the model on the training dataset.
    *   `model.predict_proba(X_test_t)[:, 1]`: Returns the probability of the passenger surviving (class 1) for the test records.
*   **📊 Visual & Statistical Interpretation:**
    *   **Accuracy:** The percentage of correct survival predictions.
    *   **Precision:** Out of all passengers predicted to survive, what percentage actually did?
    *   **Recall:** Out of all actual survivors, what percentage did the model correctly identify?
    *   **AUC-ROC (Area Under ROC Curve):** Measures how well the model separates the two classes (survived vs. deceased). A score of $0.5$ is equivalent to random guessing, while $1.0$ represents a perfect model. A typical score of $\approx 0.82$ shows strong predictive performance.

---

### 📍 Task 2: House Prices (Linear Regression Model)
*   **📍 Task Title & Business Meaning:** Estimating Property Market Valuations
    *   **The Business Story:** Build a regression model to estimate house sale prices based on physical attributes (living area, quality, garage size, and basement area).
*   **🐍 Python Code:**
    ```python
    df_house = load_dataset("house_prices_train.csv", ['GrLivArea', 'OverallQual', 'GarageCars', 'TotalBsmtSF', 'SalePrice'], simulate_house_prices)
    features_h = ['GrLivArea', 'OverallQual', 'GarageCars', 'TotalBsmtSF']
    X_h = df_house[features_h]
    y_h = df_house['SalePrice']

    X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_h, y_h, test_size=0.2, random_state=42)
    model_h = LinearRegression()
    model_h.fit(X_train_h, y_train_h)
    y_pred_h = model_h.predict(X_test_h)

    rmse_h = np.sqrt(mean_squared_error(y_test_h, y_pred_h))
    r2_h = r2_score(y_test_h, y_pred_h)

    print(f"RMSE: ${rmse_h:,.2f}")
    print(f"R-squared: {r2_h:.4f}")
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `LinearRegression()`: Initializes a model that fits a straight line equation ($y = \beta_0 + \beta_1 X_1 + \dots + \beta_n X_n$) by minimizing the sum of squared errors between actual and predicted values.
    *   `mean_squared_error()`: Calculates the average squared difference between actual and predicted prices. Taking the square root (`np.sqrt`) returns the error metric to the original scale (dollars).
*   **📊 Visual & Statistical Interpretation:**
    *   **RMSE:** Tells you, on average, how far off your predictions are. An RMSE of \$32,000 means your price predictions deviate from actual sale prices by \$32,000 on average.
    *   **R-squared ($R^2$):** The proportion of variance in the target variable explained by the input features. An $R^2 = 0.78$ means your model explains 78% of the variation in house prices. The remaining 22% is due to factors not included in the model (e.g., neighborhood or yard size).

---

### 📍 Task 3: Diabetes Indicators (Random Forest Classifier)
*   **📍 Task Title & Business Meaning:** Mapping Clinical Indicator Importance
    *   **The Business Story:** Train a Random Forest classifier to predict diabetes diagnostic status and identify which indicators (e.g., BMI, Glucose, Age) are the strongest predictors.
*   **🐍 Python Code:**
    ```python
    df_diabetes = load_dataset("diabetes.csv", ['BMI', 'Age', 'BloodPressure', 'Glucose', 'Insulin', 'Pregnancies', 'SkinThickness', 'Genetics', 'Outcome'], simulate_diabetes)
    X_d = df_diabetes.drop('Outcome', axis=1)
    y_d = df_diabetes['Outcome']

    X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(X_d, y_d, test_size=0.2, random_state=42)
    model_d = RandomForestClassifier(n_estimators=100, random_state=42)
    model_d.fit(X_train_d, y_train_d)
    
    importances = model_d.feature_importances_
    indices = np.argsort(importances)[::-1]
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=importances[indices], y=X_d.columns[indices], palette='mako')
    plt.title('Diabetes Features Importance (Random Forest)')
    plt.xlabel('Importance Score')
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `RandomForestClassifier(n_estimators=100)`: Creates an ensemble classifier that trains 100 decision trees on random subsets of the data and averages their predictions to reduce variance.
    *   `model_d.feature_importances_`: Calculates the relative importance of each feature based on how much it reduces Gini impurity across all trees.
    *   `np.argsort(importances)[::-1]`: Sorts the feature indices based on their importance scores in descending order.
*   **📊 Visual & Statistical Interpretation:**
    *   The bar chart ranks features by their predictive importance. The top bar (e.g., `Glucose` or `BMI`) indicates the feature that provides the most information gain for class separation, highlighting it as a key diagnostic indicator.

---

## 💡 EXERCISE 5: Prescriptive Analysis (Datasets 2, 9)
> **The Goal:** Recommend actions to optimize future business or operational outcomes (**"What should we do?"**).

### 📍 Task 1: House Price Sensitivity & Optimization Simulation
*   **📍 Task Title & Business Meaning:** ROI Estimation for Home Renovations
    *   **The Business Story:** Use the house price model to simulate different renovation scenarios. If a homeowner has a limited budget, should they add a garage space or invest in upgrading the home's overall build quality? We will calculate the predicted price change for each option to recommend the best strategy.
*   **🐍 Python Code:**
    ```python
    test_house = X_test_h.iloc[[0]].copy()
    base_price = model_h.predict(test_house)[0]

    # Simulation: Upgrade quality score by +1 point
    test_house_qual = test_house.copy()
    test_house_qual['OverallQual'] += 1
    qual_price = model_h.predict(test_house_qual)[0]

    print(f"Base Predicted House Price: ${base_price:,.2f}")
    print(f"Predicted Price with OverallQual +1: ${qual_price:,.2f}")
    print(f"Prescriptive Lift (OverallQual): +${qual_price - base_price:,.2f}")
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `X_test_h.iloc[[0]].copy()`: Slices the first record from the test partition to use as our base scenario.
    *   `model_h.predict(test_house_qual)[0]`: Feeds the modified scenario (with quality incremented by 1) into the regression model to calculate the new predicted sale price.
*   **📊 Visual & Statistical Interpretation:**
    *   **Prescriptive Lift:** The difference between the modified prediction and the baseline price. If upgrading the quality score by 1 point increases the predicted price by \$22,000, and the upgrade costs \$10,000 to perform, you can prescribe this action as a high-return investment.

---

### 📍 Task 2: Shipping Rule Evaluation & Recommendation Memo
*   **📍 Task Title & Business Meaning:** Prescriptive Shipping Prioritization Rules
    *   **The Business Story:** Implement a business rule to flag high-risk shipments for priority routing. We will evaluate the rule's precision to verify if it targets the late deliveries effectively, and write a prescriptive memo to the logistics manager.
*   **🐍 Python Code:**
    ```python
    # Define rule: Flag shipments with Cost > 200
    cost_col = [c for c in df_shipping.columns if 'cost' in c.lower()][0]
    df_shipping['Priority_Flag'] = (df_shipping[cost_col] > 200).astype(int)

    # Calculate rule precision
    late_col = [c for c in df_shipping.columns if 'time' in c.lower() or 'delivery' in c.lower()][0]
    priority_subset = df_shipping[df_shipping['Priority_Flag'] == 1]
    rule_precision = priority_subset[late_col].mean()
    print(f"Logistics Flag Precision (Rate of late deliveries in flagged orders): {rule_precision:.4%}")
    ```
*   **📊 Visual & Statistical Interpretation:**
    *   **Rule Precision:** The percentage of flagged high-cost shipments that were actually late. If precision is $\approx 64\%$, it means 64% of the shipments flagged by this rule would have arrived late. Prioritizing these shipments for express routing would prevent a significant portion of late deliveries.

---

## 🧬 EXERCISE 6: Principal Component Analysis (Datasets 6, 10)
> **The Goal:** Compress datasets with many features (dimensionality reduction) into fewer, uncorrelated components while retaining **95% of the variance**.

### 📍 Task 1 & 2: Credit Card Fraud PCA & Scree Plot
*   **📍 Task Title & Business Meaning:** Compressing Financial Fraud Features
    *   **The Business Story:** A bank is tracking 28 different transaction metrics (`V1` to `V28`) to detect fraud. Training models on 28 features is computationally expensive and prone to overfitting. We will use PCA to compress these features and draw a Scree Plot to find the minimum number of components needed to retain 95% of the information.
*   **🐍 Python Code:**
    ```python
    df_fraud = load_dataset("creditcard.csv", [f'V{i}' for i in range(1, 29)] + ['Amount', 'Class'], simulate_creditcard)
    features_f = [f'V{i}' for i in range(1, 29)]
    
    # Scale data before PCA
    X_f = StandardScaler().fit_transform(df_fraud[features_f])

    pca_f = PCA()
    pca_f.fit(X_f)

    # Scree Plot
    plt.figure(figsize=(10, 5))
    plt.plot(range(1, 29), np.cumsum(pca_f.explained_variance_ratio_), marker='o', color='darkorange')
    plt.axhline(y=0.95, color='red', linestyle='--', label='95% Explained Variance')
    plt.title('PCA Scree Plot: Credit Card Fraud Features')
    plt.xlabel('Number of Components')
    plt.ylabel('Cumulative Variance Explained')
    plt.legend()
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `StandardScaler().fit_transform()`: Centers the features around a mean of 0 with a standard deviation of 1. PCA is highly sensitive to variance scale, so variables with large raw values would dominate the components if not standardized first.
    *   `PCA()`: Computes the principal components (eigenvalues and eigenvectors) of the standardized covariance matrix.
    *   `np.cumsum(pca_f.explained_variance_ratio_)`: Calculates the cumulative sum of the variance explained by each consecutive component.
*   **📊 Visual & Statistical Interpretation:**
    *   **Scree Plot:** The curve shows the cumulative variance explained. The intersection with the red line ($0.95$) shows how many components are needed to capture 95% of the information (e.g., 12 components instead of the original 28 features), allowing you to simplify your model inputs.

---

### 📍 Task 3: PCA Loading Scores & Model Rebuild
*   **📍 Task Title & Business Meaning:** Evaluating Component Composition & Model Accuracy
    *   **The Business Story:** Apply PCA to the diabetes dataset, check which physical attributes contribute the most to the first principal component (PC1), and compare a model trained on the compressed components against one trained on the raw features.
*   **🐍 Python Code:**
    ```python
    X_diab_scaled = StandardScaler().fit_transform(X_d)
    
    # Compress to 5 components
    pca_d = PCA(n_components=5)
    X_diab_pca = pca_d.fit_transform(X_diab_scaled)

    # Display PC1 loadings
    pc1_loadings = pd.Series(pca_d.components_[0], index=X_d.columns).sort_values(ascending=False)
    print("PC1 Loadings:\n", pc1_loadings)

    # Rebuild model with PCA components
    X_train_pca, X_test_pca, y_train_pca, y_test_pca = train_test_split(X_diab_pca, y_d, test_size=0.2, random_state=42)
    rf_pca = RandomForestClassifier(random_state=42)
    rf_pca.fit(X_train_pca, y_train_pca)
    y_pred_pca = rf_pca.predict(X_test_pca)
    print("Accuracy with 5 PCA components:", accuracy_score(y_test_pca, y_pred_pca))
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `pca_d.components_[0]`: Extracts the eigenvectors for the first principal component (PC1).
    *   `pd.Series(..., index=X_d.columns)`: Maps the loading coefficients back to the original feature names.
*   **📊 Visual & Statistical Interpretation:**
    *   **Loadings:** Coefficients representing the correlation between the original features and the new component. If columns like `Glucose`, `BMI`, and `Insulin` have high positive values on PC1, then PC1 primarily represents **"General Metabolic Risk."**
    *   **Accuracy Comparison:** A model trained on the 5 PCA components might show a slight drop in accuracy compared to the raw features model, but it is much faster to run, requires less memory, and is more robust against overfitting.

---

## 🎨 EXERCISE 7: Cluster Analysis (Datasets 3, 7)
> **The Goal:** Group similar observations together (customer profiling) without pre-defined target labels (unsupervised learning).

### 📍 Task 1: Mall Customers K-Means & The Elbow Method
*   **📍 Task Title & Business Meaning:** Customer Behavioral Segmentation
    *   **The Business Story:** segment mall retail customers based on Annual Income and Spending Score. We will use the Elbow Method to find the optimal number of groups to target with customized marketing campaigns.
*   **🐍 Python Code:**
    ```python
    df_mall = load_dataset("customers.csv", ['Annual Income (k$)', 'Spending Score (1-100)'], simulate_customers)
    X_mall = df_mall[['Annual Income (k$)', 'Spending Score (1-100)']]
    X_mall_scaled = StandardScaler().fit_transform(X_mall)

    # Elbow Method
    wcss = []
    for k in range(1, 11):
        kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init='auto')
        kmeans.fit(X_mall_scaled)
        wcss.append(kmeans.inertia_)

    plt.figure(figsize=(8, 4))
    plt.plot(range(1, 11), wcss, marker='o', color='purple')
    plt.title('The Elbow Method (Mall Customers)')
    plt.xlabel('Number of Clusters (K)')
    plt.ylabel('WCSS (Inertia)')
    plt.show()
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `KMeans(n_clusters=k, init='k-means++')`: Initializes the K-Means clustering algorithm. `init='k-means++'` selects initial cluster centers using a smart probability distribution to accelerate convergence.
    *   `kmeans.inertia_`: Returns the Within-Cluster Sum of Squares (WCSS), measuring the sum of squared distances from each point to its assigned cluster center.
*   **📊 Visual & Statistical Interpretation:**
    *   **Elbow Chart:** Plots WCSS against the number of clusters ($K$). As $K$ increases, WCSS decreases. The point where the rate of decrease slows down and forms an "elbow" (typically $K=5$ here) represents the optimal number of customer segments.
    *   **Segment Interpretations:**
        1.  *VIPs:* High Income, High Spending.
        2.  *Conservative:* High Income, Low Spending.
        3.  *Impulsive:* Low Income, High Spending.
        4.  *Frugal:* Low Income, Low Spending.
        5.  *Standard:* Average Income, Average Spending.

---

## 🛒 EXERCISE 8: Association Analysis (Dataset 4)
> **The Goal:** Identify items that frequently co-occur in transaction logs (market basket analysis).

### 📍 Task 1 & 2: Retail Market Basket Rules
*   **📍 Task Title & Business Meaning:** Transaction Co-occurrence Mining
    *   **The Business Story:** Mine retail transaction logs (`OnlineRetail.csv`) to identify which products are frequently purchased together. This information will be used to optimize shelf layouts, recommend items at checkout, or create product bundles.
*   **🐍 Python Code:**
    ```python
    df_retail = load_dataset("OnlineRetail.csv", ['InvoiceNo', 'Description', 'Quantity', 'Country'], simulate_retail)
    df_uk = df_retail[(df_retail['Country'] == 'United Kingdom') & (df_retail['Quantity'] > 0)]

    # Pivot to basket matrix (1 if item in transaction, else 0)
    basket = df_uk.groupby(['InvoiceNo', 'Description'])['Quantity'].sum().unstack().reset_index().fillna(0).set_index('InvoiceNo')
    basket = (basket > 0).astype(int)

    # Run Apriori and generate association rules
    frequent_itemsets = apriori(basket, min_support=0.05, use_colnames=True)
    rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.3)
    rules_sorted = rules.sort_values(by='lift', ascending=False).head(10)
    display(rules_sorted)
    ```
*   **🔍 Code & Syntax Breakdown:**
    *   `groupby(['InvoiceNo', 'Description'])['Quantity'].sum().unstack()`: Pivots the transaction list into a matrix where rows are Invoice numbers, columns are item descriptions, and cells show the quantities purchased.
    *   `basket = (basket > 0).astype(int)`: Converts quantities to binary values (1 if the item was in the basket, 0 if not).
    *   `apriori(..., min_support=0.05)`: Finds item combinations that appear in at least 5% of all transactions.
    *   `association_rules(..., metric='confidence', min_threshold=0.3)`: Generates rules where the conditional probability (confidence) of buying item B given item A is at least 30%.
*   **📊 Visual & Statistical Interpretation:**
    *   **Support:** How frequently the item combination appears in the entire dataset.
    *   **Confidence:** The conditional probability that a customer buys item B given they bought item A.
    *   **Lift:** How much more likely the items are bought together compared to being purchased independently.
        *   $\text{Lift} > 1$: Positive association.
        *   $\text{Lift} = 1$: Independence (no relationship).
        *   $\text{Lift} < 1$: Negative association.
    *   **Actionable Recommendation:** If the rule `{SWEET CHILI SAUCE} -> {CHICKEN NUGGETS}` has a lift of 3.5, you can prescribe placing these items adjacent to each other on the shelves or bundling them together in promotions.
