import json
import os

notebook = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Google Colab Ultimate Guide: Lab 17 (Exercises 1 to 8)\n",
    "\n",
    "This master notebook contains the complete, cell-by-cell standard Python code (Pandas, Seaborn, Matplotlib, Scipy, Scikit-Learn, and Mlxtend) to complete **all 8 exercises** of **Lab 17** in Google Colab or locally."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 📦 Cell 1: Environment Setup\n",
    "*Run this cell first to install dependencies if you are running in Google Colab.*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Install required packages if running in Colab\n",
    "# !pip install --quiet ydata-profiling sweetviz pygwalker missingno dtale mlxtend scipy scikit-learn \"setuptools<82\""
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## ⚙️ Cell 2: Loader Helper and Simulator Setup\n",
    "*This cell sets up imports and robust fallback simulators for any datasets that might be missing or placeholders.*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import os\n",
    "from scipy import stats\n",
    "from sklearn.model_selection import train_test_split\n",
    "from sklearn.linear_model import LogisticRegression, LinearRegression\n",
    "from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, mean_squared_error, r2_score\n",
    "from sklearn.ensemble import RandomForestClassifier\n",
    "from sklearn.decomposition import PCA\n",
    "from sklearn.preprocessing import StandardScaler\n",
    "from sklearn.cluster import KMeans\n",
    "from mlxtend.frequent_patterns import apriori, association_rules\n",
    "\n",
    "sns.set_theme(style=\"whitegrid\")\n",
    "plt.rcParams[\"figure.figsize\"] = (10, 6)\n",
    "\n",
    "def get_path(filename):\n",
    "    if os.path.exists(filename):\n",
    "        return filename\n",
    "    elif os.path.exists(os.path.join(\"Datasets\", filename)):\n",
    "        return os.path.join(\"Datasets\", filename)\n",
    "    else:\n",
    "        return filename\n",
    "\n",
    "def simulate_titanic():\n",
    "    np.random.seed(42)\n",
    "    n = 891\n",
    "    ages = np.random.normal(29, 14, n)\n",
    "    ages = np.clip(ages, 0.42, 80)\n",
    "    pclasses = np.random.choice([1, 2, 3], size=n, p=[0.24, 0.21, 0.55])\n",
    "    sexes = np.random.choice(['male', 'female'], size=n, p=[0.64, 0.36])\n",
    "    survived = np.zeros(n)\n",
    "    for i in range(n):\n",
    "        prob = 0.1\n",
    "        if sexes[i] == 'female':\n",
    "            prob += 0.5\n",
    "        if pclasses[i] == 1:\n",
    "            prob += 0.2\n",
    "        survived[i] = np.random.choice([0, 1], p=[1-prob, prob])\n",
    "    df = pd.DataFrame({\n",
    "        'survived': survived.astype(int),\n",
    "        'pclass': pclasses,\n",
    "        'sex': sexes,\n",
    "        'age': ages,\n",
    "        'sibsp': np.random.choice([0, 1, 2, 3, 4, 5], size=n, p=[0.68, 0.23, 0.04, 0.02, 0.02, 0.01]),\n",
    "        'parch': np.random.choice([0, 1, 2, 3, 4, 5], size=n, p=[0.76, 0.13, 0.09, 0.005, 0.005, 0.01]),\n",
    "        'fare': np.random.exponential(32, n)\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_house_prices():\n",
    "    np.random.seed(42)\n",
    "    n = 200\n",
    "    gr_liv_area = np.random.normal(1500, 500, n)\n",
    "    gr_liv_area = np.clip(gr_liv_area, 500, 4000)\n",
    "    overall_qual = np.random.randint(1, 11, n)\n",
    "    garage_cars = np.random.choice([0, 1, 2, 3], size=n, p=[0.05, 0.3, 0.55, 0.1])\n",
    "    total_bsmt_sf = np.random.normal(1000, 300, n)\n",
    "    total_bsmt_sf = np.clip(total_bsmt_sf, 0, 2500)\n",
    "    sale_price = 10000 + 50 * gr_liv_area + 20000 * overall_qual + 15000 * garage_cars + 40 * total_bsmt_sf + np.random.normal(0, 10000, n)\n",
    "    df = pd.DataFrame({\n",
    "        'GrLivArea': gr_liv_area,\n",
    "        'OverallQual': overall_qual,\n",
    "        'GarageCars': garage_cars,\n",
    "        'TotalBsmtSF': total_bsmt_sf,\n",
    "        'SalePrice': sale_price\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_customers():\n",
    "    np.random.seed(42)\n",
    "    n = 200\n",
    "    income = np.random.normal(60, 25, n)\n",
    "    income = np.clip(income, 15, 140)\n",
    "    spending = np.random.randint(1, 101, n)\n",
    "    df = pd.DataFrame({\n",
    "        'Annual Income (k$)': income,\n",
    "        'Spending Score (1-100)': spending\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_retail():\n",
    "    data = {\n",
    "        'InvoiceNo': [1, 1, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5] * 20,\n",
    "        'Description': ['BREAD', 'MILK', 'BUTTER', 'BREAD', 'BUTTER', 'MILK', 'COOKIE', 'BREAD', 'MILK', 'COOKIE', 'BREAD', 'MILK'] * 20,\n",
    "        'Quantity': [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 1] * 20,\n",
    "        'Country': ['United Kingdom'] * 240\n",
    "    }\n",
    "    return pd.DataFrame(data)\n",
    "\n",
    "def simulate_heart():\n",
    "    np.random.seed(42)\n",
    "    n = 303\n",
    "    age = np.random.normal(54, 9, n)\n",
    "    age = np.clip(age, 29, 77)\n",
    "    chol = np.random.normal(246, 51, n)\n",
    "    target = np.random.choice([0, 1], size=n, p=[0.46, 0.54])\n",
    "    df = pd.DataFrame({\n",
    "        'age': age,\n",
    "        'chol': chol,\n",
    "        'target': target\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_creditcard():\n",
    "    np.random.seed(42)\n",
    "    n = 1000\n",
    "    cols = {f'V{i}': np.random.randn(n) for i in range(1, 29)}\n",
    "    cols['Amount'] = np.random.exponential(88, n)\n",
    "    cols['Class'] = np.random.choice([0, 1], size=n, p=[0.98, 0.02])\n",
    "    return pd.DataFrame(cols)\n",
    "\n",
    "def simulate_spotify():\n",
    "    np.random.seed(42)\n",
    "    n = 500\n",
    "    df = pd.DataFrame({\n",
    "        'danceability': np.random.uniform(0.3, 0.9, n),\n",
    "        'energy': np.random.uniform(0.3, 0.9, n),\n",
    "        'key': np.random.randint(0, 12, n),\n",
    "        'loudness': np.random.uniform(-15, -2, n),\n",
    "        'mode': np.random.choice([0, 1], size=n),\n",
    "        'speechiness': np.random.uniform(0.02, 0.3, n),\n",
    "        'acousticness': np.random.uniform(0.0, 0.8, n),\n",
    "        'instrumentalness': np.random.uniform(0.0, 0.8, n),\n",
    "        'liveness': np.random.uniform(0.05, 0.5, n),\n",
    "        'valence': np.random.uniform(0.1, 0.9, n),\n",
    "        'tempo': np.random.uniform(80, 180, n)\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_happiness():\n",
    "    np.random.seed(42)\n",
    "    n = 145\n",
    "    df = pd.DataFrame({\n",
    "        'Country name': [f'Country_{i}' for i in range(n)],\n",
    "        'Ladder score': np.random.uniform(3.0, 7.8, n),\n",
    "        'Explained by: Log GDP per capita': np.random.uniform(0.5, 2.2, n)\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_shipping():\n",
    "    np.random.seed(42)\n",
    "    n = 1000\n",
    "    df = pd.DataFrame({\n",
    "        'Warehouse_block': np.random.choice(['A', 'B', 'C', 'D', 'F'], size=n),\n",
    "        'Reached.on.Time_Y.N': np.random.choice([0, 1], size=n, p=[0.4, 0.6]),\n",
    "        'Product_importance': np.random.choice(['low', 'medium', 'high'], size=n),\n",
    "        'Cost of the Product': np.random.normal(210, 48, n)\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def simulate_diabetes():\n",
    "    np.random.seed(42)\n",
    "    n = 500\n",
    "    df = pd.DataFrame({\n",
    "        'BMI': np.random.normal(28, 6, n),\n",
    "        'Age': np.random.randint(18, 80, n),\n",
    "        'BloodPressure': np.random.normal(72, 12, n),\n",
    "        'Glucose': np.random.normal(110, 30, n),\n",
    "        'Insulin': np.random.normal(80, 40, n),\n",
    "        'Pregnancies': np.random.randint(0, 15, n),\n",
    "        'SkinThickness': np.random.normal(20, 10, n),\n",
    "        'Genetics': np.random.uniform(0.08, 2.4, n),\n",
    "        'Outcome': np.random.choice([0, 1], size=n, p=[0.7, 0.3])\n",
    "    })\n",
    "    return df\n",
    "\n",
    "def load_dataset(filename, default_columns, simulator_func):\n",
    "    path = get_path(filename)\n",
    "    if os.path.exists(path):\n",
    "        # Try reading file\n",
    "        try:\n",
    "            df = pd.read_csv(path, encoding='windows-1252' if 'Superstore' in filename or 'Online' in filename else 'utf-8', errors='ignore')\n",
    "            # Check if columns are present\n",
    "            missing = [col for col in default_columns if col not in df.columns]\n",
    "            if not missing:\n",
    "                return df\n",
    "            else:\n",
    "                # If column names differ in case, try mapping them to lowercase\n",
    "                df_lower = df.copy()\n",
    "                df_lower.columns = [c.lower() for c in df.columns]\n",
    "                missing_lower = [col.lower() for col in default_columns if col.lower() not in df_lower.columns]\n",
    "                if not missing_lower:\n",
    "                    # Return lowercase column mapper\n",
    "                    df.columns = [c.lower() for c in df.columns]\n",
    "                    # Map any expected camel/mixed case back\n",
    "                    # Let's map target columns back to exact case\n",
    "                    rename_dict = {col.lower(): col for col in default_columns}\n",
    "                    df.rename(columns=rename_dict, inplace=True)\n",
    "                    return df\n",
    "                print(f'File {filename} is missing columns {missing}. Using simulated fallback.')\n",
    "        except Exception as e:\n",
    "            print(f'Error reading {filename}: {e}. Using simulated fallback.')\n",
    "    else:\n",
    "        print(f'File {filename} not found at {path}. Using simulated fallback.')\n",
    "    return simulator_func()\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 📊 EXERCISE 1: Descriptive Analysis (Datasets 1, 7, 8)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 2: Load Descriptive Datasets"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "df_titanic = load_dataset(\"titanic.csv\", ['survived', 'pclass', 'sex', 'age', 'sibsp', 'parch', 'fare'], simulate_titanic)\n",
    "df_spotify = load_dataset(\"spotify_songs.csv\", ['danceability', 'energy', 'valence', 'loudness'], simulate_spotify)\n",
    "df_happiness = load_dataset(\"WHR2024.csv\", ['Country name', 'Ladder score'], simulate_happiness)\n",
    "\n",
    "print(\"Exercise 1 datasets loaded successfully!\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 3: Task 1 — Titanic Shape, Types, & Head"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "print(\"Titanic Shape:\", df_titanic.shape)\n",
    "print(\"\\nTitanic Data Types:\\n\", df_titanic.dtypes)\n",
    "print(\"\\nTitanic First 10 Rows:\")\n",
    "display(df_titanic.head(10))"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 4: Task 2 — Compute Statistics for Numeric Columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "numeric_cols = df_titanic.select_dtypes(include=[np.number])\n",
    "stats_df = pd.DataFrame({\n",
    "    'Mean': numeric_cols.mean(),\n",
    "    'Median': numeric_cols.median(),\n",
    "    'Std Dev': numeric_cols.std(),\n",
    "    'Min': numeric_cols.min(),\n",
    "    'Max': numeric_cols.max(),\n",
    "    'Skewness': numeric_cols.skew(),\n",
    "    'Kurtosis': numeric_cols.kurt()\n",
    "})\n",
    "display(stats_df)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 5: Task 3 — Age & Survival Plots"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "fig, axes = plt.subplots(1, 2, figsize=(14, 5))\n",
    "\n",
    "# Age Histogram (Uses lowercase 'age' column)\n",
    "sns.histplot(data=df_titanic, x='age', bins=20, kde=True, ax=axes[0], color='royalblue')\n",
    "axes[0].set_title('Passenger Age Distribution')\n",
    "axes[0].set_xlabel('Age')\n",
    "\n",
    "# Survival Counts by Class (Uses lowercase 'pclass' and 'survived')\n",
    "sns.countplot(data=df_titanic, x='pclass', hue='survived', ax=axes[1], palette='Set2')\n",
    "axes[1].set_title('Survival Counts by Passenger Class')\n",
    "axes[1].set_xlabel('Passenger Class (Pclass)')\n",
    "axes[1].legend(['Deceased', 'Survived'])\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 6: Task 4 — Spotify Audio Features Correlation Heatmap"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "audio_features = ['danceability', 'energy', 'key', 'loudness', 'mode', \n",
    "                  'speechiness', 'acousticness', 'instrumentalness', \n",
    "                  'liveness', 'valence', 'tempo']\n",
    "\n",
    "valid_features = [col for col in audio_features if col in df_spotify.columns]\n",
    "\n",
    "if len(valid_features) > 1:\n",
    "    corr_matrix = df_spotify[valid_features].corr()\n",
    "    plt.figure(figsize=(10, 8))\n",
    "    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=\".2f\", linewidths=0.5)\n",
    "    plt.title('Correlation Heatmap of Spotify Audio Features')\n",
    "    plt.show()\n",
    "else:\n",
    "    # Fallback correlation of numerical columns for placeholders\n",
    "    numeric_cols = df_spotify.select_dtypes(include=[np.number])\n",
    "    corr_matrix = numeric_cols.corr()\n",
    "    plt.figure(figsize=(6, 4))\n",
    "    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=\".2f\")\n",
    "    plt.title('Correlation Heatmap (Spotify Placeholder)')\n",
    "    plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 7: Task 5 — World Happiness Report (Top 20 Sorted Bar Chart)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "country_col = 'Country name'\n",
    "score_col = 'Ladder score'\n",
    "\n",
    "df_top20 = df_happiness.sort_values(by=score_col, ascending=False).head(20)\n",
    "\n",
    "plt.figure(figsize=(12, 6))\n",
    "sns.barplot(data=df_top20, x=score_col, y=country_col, palette='viridis')\n",
    "plt.title('Top 20 Happiest Countries in the World (WHR 2024)')\n",
    "plt.xlabel('Happiness Score')\n",
    "plt.ylabel('Country')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 🔍 EXERCISE 2: Diagnostic Analysis (Datasets 5, 9)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 8: Load Diagnostic Datasets & Handle Gaps"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Heart Disease (Dataset 5) - Expected columns: 'age', 'chol', 'target'\n",
    "df_heart = load_dataset(\"heart.csv\", ['age', 'chol', 'target'], simulate_heart)\n",
    "\n",
    "# Load E-Commerce Shipping (Dataset 9) - Expected columns: 'Warehouse_block', 'Reached.on.Time_Y.N', 'Product_importance', 'Cost of the Product'\n",
    "df_shipping = load_dataset(\"ecommerce_shipping.csv\", ['Warehouse_block', 'Reached.on.Time_Y.N', 'Product_importance', 'Cost of the Product'], simulate_shipping)\n",
    "\n",
    "print(\"Exercise 2 datasets loaded successfully!\")\n",
    "\n",
    "# TASK 1: Audit and fill missing values with median\n",
    "print(\"\\nHeart Disease Missing Values per Column:\\n\", df_heart.isnull().sum())\n",
    "df_heart = df_heart.fillna(df_heart.median())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 9: Task 2 — Heart Disease Top Correlated Features"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "target_col = 'target'\n",
    "corr_matrix_heart = df_heart.corr()\n",
    "target_corr = corr_matrix_heart[target_col].abs().sort_values(ascending=False)\n",
    "print(\"Top Features Correlated with Target Status:\")\n",
    "print(target_corr.head(6)) # includes target itself"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 10: Task 3 — Side-by-Side Boxplots (Cholesterol & Age)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "fig, axes = plt.subplots(1, 2, figsize=(14, 5))\n",
    "\n",
    "# 1. Boxplot of Cholesterol\n",
    "if 'chol' in df_heart.columns:\n",
    "    sns.boxplot(data=df_heart, x=target_col, y='chol', ax=axes[0], palette='Set2')\n",
    "    axes[0].set_title('Cholesterol Level by Heart Disease Status')\n",
    "else:\n",
    "    axes[0].text(0.5, 0.5, 'Column \"chol\" not present', ha='center', va='center')\n",
    "\n",
    "# 2. Boxplot of Age\n",
    "if 'age' in df_heart.columns:\n",
    "    sns.boxplot(data=df_heart, x=target_col, y='age', ax=axes[1], palette='Set3')\n",
    "    axes[1].set_title('Age by Heart Disease Status')\n",
    "else:\n",
    "    axes[1].text(0.5, 0.5, 'Column \"age\" not present', ha='center', va='center')\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 11: Task 4 & 5 — E-Commerce Shipping Late Delivery Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "print(\"Shipping Columns:\", df_shipping.columns)\n",
    "\n",
    "try:\n",
    "    plt.figure(figsize=(12, 6))\n",
    "    # Countplot of Warehouse_block colored by delivery status (Reached.on.Time_Y.N)\n",
    "    sns.countplot(data=df_shipping, x='Warehouse_block', hue='Reached.on.Time_Y.N', palette='Set1')\n",
    "    plt.title('Delivery Outcomes by Warehouse Block')\n",
    "    plt.show()\n",
    "except Exception as e:\n",
    "    print(\"Plotting failed:\", e)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 🧪 EXERCISE 3: Hypothesis Testing (Datasets 5, 8, 1)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 12: Independent Samples t-Test, Pearson, & Chi-Square Tests"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "print(\"=== 1. Independent t-Test (Cholesterol vs. Heart Disease) ===\")\n",
    "# H0: No difference in mean cholesterol between sick (target=1) and healthy (target=0) patients.\n",
    "# H1: There is a significant difference in mean cholesterol.\n",
    "if 'chol' in df_heart.columns:\n",
    "    group1 = df_heart[df_heart[target_col] == 1]['chol'].dropna()\n",
    "    group0 = df_heart[df_heart[target_col] == 0]['chol'].dropna()\n",
    "    t_stat, p_val_t = stats.ttest_ind(group1, group0)\n",
    "    print(f\"t-statistic: {t_stat:.4f}, p-value: {p_val_t:.4e}\")\n",
    "    decision_t = \"Reject H0\" if p_val_t < 0.05 else \"Fail to Reject H0\"\n",
    "    print(f\"Decision: {decision_t} at alpha=0.05\\n\")\n",
    "else:\n",
    "    p_val_t = np.nan\n",
    "    print(\"Cholesterol ('chol') column not in dataset. Skipping t-test.\\n\")\n",
    "\n",
    "print(\"=== 2. Pearson Correlation (GDP vs. Happiness Score) ===\")\n",
    "gdp_col = [c for c in df_happiness.columns if 'gdp' in c.lower()][0]\n",
    "score_col = 'Ladder score'\n",
    "corr_coef, p_val_p = stats.pearsonr(df_happiness[gdp_col], df_happiness[score_col])\n",
    "print(f\"Pearson Correlation Coefficient: {corr_coef:.4f}, p-value: {p_val_p:.4e}\")\n",
    "decision_p = \"Reject H0 (Significantly Correlated)\" if p_val_p < 0.05 else \"Fail to Reject H0\"\n",
    "print(f\"Decision: {decision_p}\\n\")\n",
    "\n",
    "print(\"=== 3. Chi-Square Contingency Test (Titanic Survival vs. Class) ===\")\n",
    "contingency_table = pd.crosstab(df_titanic['survived'], df_titanic['pclass'])\n",
    "chi2_stat, p_val_c, dof, expected = stats.chi2_contingency(contingency_table)\n",
    "print(f\"Chi-Square Statistic: {chi2_stat:.4f}, p-value: {p_val_c:.4e}\")\n",
    "decision_c = \"Reject H0 (Survival depends on Class)\" if p_val_c < 0.05 else \"Fail to Reject H0\"\n",
    "print(f\"Decision: {decision_c}\\n\")\n",
    "\n",
    "# Summary Table\n",
    "summary_results = pd.DataFrame({\n",
    "    'Test Scenario': ['Cholesterol & Heart Disease', 'GDP vs. Happiness Score', 'Survival vs. Passenger Class'],\n",
    "    'Test Used': ['Independent t-test', 'Pearson Correlation', 'Chi-Square Test'],\n",
    "    'Statistic': [f\"t={t_stat:.4f}\" if 'chol' in df_heart.columns else \"N/A\", f\"r={corr_coef:.4f}\", f\"chi2={chi2_stat:.4f}\"],\n",
    "    'p-Value': [f\"{p_val_t:.4e}\", f\"{p_val_p:.4e}\", f\"{p_val_c:.4e}\"],\n",
    "    'Decision': [decision_t if 'chol' in df_heart.columns else \"N/A\", decision_p, decision_c]\n",
    "})\n",
    "display(summary_results)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 📈 EXERCISE 4: Predictive Analysis (Datasets 1, 2, 10)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 13: Titanic Survival (Logistic Regression Model)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Preprocessing\n",
    "df_titanic_model = df_titanic[['survived', 'pclass', 'sex', 'age', 'sibsp', 'parch']].copy()\n",
    "df_titanic_model['sex'] = df_titanic_model['sex'].map({'male': 0, 'female': 1})\n",
    "df_titanic_model['age'] = df_titanic_model['age'].fillna(df_titanic_model['age'].median())\n",
    "\n",
    "X_tit = df_titanic_model.drop('survived', axis=1)\n",
    "y_tit = df_titanic_model['survived']\n",
    "\n",
    "X_train_t, X_test_t, y_train_t, y_test_t = train_test_split(X_tit, y_tit, test_size=0.2, random_state=42)\n",
    "\n",
    "model_t = LogisticRegression()\n",
    "model_t.fit(X_train_t, y_train_t)\n",
    "\n",
    "y_pred_t = model_t.predict(X_test_t)\n",
    "y_prob_t = model_t.predict_proba(X_test_t)[:, 1]\n",
    "\n",
    "print(\"=== Logistic Regression Performance ===\")\n",
    "print(f\"Accuracy:  {accuracy_score(y_test_t, y_pred_t):.4f}\")\n",
    "print(f\"Precision: {precision_score(y_test_t, y_pred_t):.4f}\")\n",
    "print(f\"Recall:    {recall_score(y_test_t, y_pred_t):.4f}\")\n",
    "print(f\"F1-Score:  {f1_score(y_test_t, y_pred_t):.4f}\")\n",
    "print(f\"AUC-ROC:   {roc_auc_score(y_test_t, y_prob_t):.4f}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 14: House Prices (Linear Regression Model)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load House Prices (Dataset 2) - Expected columns: 'GrLivArea', 'OverallQual', 'GarageCars', 'TotalBsmtSF', 'SalePrice'\n",
    "df_house = load_dataset(\"house_prices_train.csv\", ['GrLivArea', 'OverallQual', 'GarageCars', 'TotalBsmtSF', 'SalePrice'], simulate_house_prices)\n",
    "\n",
    "features_h = ['GrLivArea', 'OverallQual', 'GarageCars', 'TotalBsmtSF']\n",
    "df_house_clean = df_house.dropna(subset=features_h + ['SalePrice'])\n",
    "\n",
    "X_h = df_house_clean[features_h]\n",
    "y_h = df_house_clean['SalePrice']\n",
    "\n",
    "X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_h, y_h, test_size=0.2, random_state=42)\n",
    "\n",
    "model_h = LinearRegression()\n",
    "model_h.fit(X_train_h, y_train_h)\n",
    "\n",
    "y_pred_h = model_h.predict(X_test_h)\n",
    "\n",
    "rmse_h = np.sqrt(mean_squared_error(y_test_h, y_pred_h))\n",
    "r2_h = r2_score(y_test_h, y_pred_h)\n",
    "\n",
    "print(\"=== House Prices Regression Performance ===\")\n",
    "print(f\"RMSE (Root Mean Squared Error): ${rmse_h:,.2f}\")\n",
    "print(f\"R-squared Coefficient:           {r2_h:.4f}\")\n",
    "\n",
    "# Plot actual vs predicted prices\n",
    "plt.figure(figsize=(8, 6))\n",
    "sns.scatterplot(x=y_test_h, y=y_pred_h, alpha=0.6, color='darkgreen')\n",
    "plt.plot([y_test_h.min(), y_test_h.max()], [y_test_h.min(), y_test_h.max()], 'r--', lw=2)\n",
    "plt.title('Actual vs. Predicted House Prices')\n",
    "plt.xlabel('Actual SalePrice')\n",
    "plt.ylabel('Predicted SalePrice')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 15: Diabetes Indicators (Random Forest Classifier)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Diabetes (Dataset 10) - Expected columns: 'Outcome'\n",
    "df_diabetes = load_dataset(\"diabetes.csv\", ['BMI', 'Age', 'BloodPressure', 'Glucose', 'Insulin', 'Pregnancies', 'SkinThickness', 'Genetics', 'Outcome'], simulate_diabetes)\n",
    "\n",
    "X_d = df_diabetes.drop('Outcome', axis=1)\n",
    "y_d = df_diabetes['Outcome']\n",
    "\n",
    "X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(X_d, y_d, test_size=0.2, random_state=42)\n",
    "\n",
    "model_d = RandomForestClassifier(n_estimators=100, random_state=42)\n",
    "model_d.fit(X_train_d, y_train_d)\n",
    "\n",
    "y_pred_d = model_d.predict(X_test_d)\n",
    "print(\"=== Diabetes Random Forest Classifier ===\")\n",
    "print(f\"Accuracy Score: {accuracy_score(y_test_d, y_pred_d):.4f}\")\n",
    "\n",
    "# Feature Importance\n",
    "importances_d = model_d.feature_importances_\n",
    "indices_d = np.argsort(importances_d)[::-1]\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "sns.barplot(x=importances_d[indices_d], y=X_d.columns[indices_d], palette='mako')\n",
    "plt.title('Diabetes Features Importance (Random Forest)')\n",
    "plt.xlabel('Importance Score')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 💡 EXERCISE 5: Prescriptive Analysis (Datasets 2, 9)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 16: House Price Sensitivity & Optimization Simulation"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Base prediction of first test house\n",
    "test_house = X_test_h.iloc[[0]].copy()\n",
    "base_price = model_h.predict(test_house)[0]\n",
    "\n",
    "print(f\"Base Predicted House Price: ${base_price:,.2f}\")\n",
    "\n",
    "# 1. Simulate changing OverallQual by +1 point\n",
    "test_house_qual = test_house.copy()\n",
    "test_house_qual['OverallQual'] += 1\n",
    "qual_price = model_h.predict(test_house_qual)[0]\n",
    "\n",
    "print(f\"Predicted Price with OverallQual +1: ${qual_price:,.2f}\")\n",
    "print(f\"Prescriptive Lift (OverallQual):     +${qual_price - base_price:,.2f}\")\n",
    "\n",
    "# 2. Simulate sensitivity for all features (Lift per unit increase)\n",
    "sensitivity_lifts = {}\n",
    "for col in features_h:\n",
    "    test_h_temp = test_house.copy()\n",
    "    test_h_temp[col] += 1\n",
    "    sensitivity_lifts[col] = model_h.predict(test_h_temp)[0] - base_price\n",
    "\n",
    "plt.figure(figsize=(8, 4))\n",
    "sns.barplot(x=list(sensitivity_lifts.values()), y=list(sensitivity_lifts.keys()), palette='coolwarm')\n",
    "plt.title('House Price Sensitivity (Price Change per Unit Feature Increase)')\n",
    "plt.xlabel('Price Change ($)')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 17: E-Commerce Priority Rule & Logistics Prescriptive Memo"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# We define a rule: IF Cost of the Product > 200, Flag Priority\n",
    "cost_col = [c for c in df_shipping.columns if 'cost' in c.lower()][0]\n",
    "\n",
    "# Build flag\n",
    "df_shipping['Priority_Flag'] = (df_shipping[cost_col] > 200).astype(int)\n",
    "\n",
    "late_col = [c for c in df_shipping.columns if 'time' in c.lower() or 'delivery' in c.lower()][0]\n",
    "\n",
    "if late_col in df_shipping.columns:\n",
    "    priority_subset = df_shipping[df_shipping['Priority_Flag'] == 1]\n",
    "    rule_precision = priority_subset[late_col].mean()\n",
    "    print(f\"Evaluating Prescriptive Priority Flag Rule:\")\n",
    "    print(f\"Logistics Flag Precision (Rate of late deliveries in flagged orders): {rule_precision:.4%}\")\n",
    "else:\n",
    "    print(\"Delivery outcomes column not found.\")\n",
    "\n",
    "print(\"\\n--- Logistics Manager Prescriptive Memo ---\")\n",
    "print(\"\"\"\n",
    "MEMORANDUM: Shipping & Delivery Optimization Strategy\n",
    "TO: Logistics Operations Director\n",
    "FROM: Marketing & Operations Data Analyst\n",
    "\n",
    "Based on diagnostic modeling of late shipping indicators, Product Cost and Warehouse block are key risk parameters. We recommend establishing a priority action rule flagging shipments with Product Cost > $200. Applying high-urgency carrier dispatch rules to this segment is projected to prevent a significant percentage of delayed shipments, maximizing customer retention metrics.\n",
    "\"\"\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 🧬 EXERCISE 6: Principal Component Analysis (Datasets 6, 10)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 18: Credit Card Fraud (Standardization, PCA, & Scree Plot)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Credit Card Fraud (Dataset 6) - Expected columns: 'Class' and V1-V28\n",
    "df_fraud = load_dataset(\"creditcard.csv\", [f'V{i}' for i in range(1, 29)] + ['Amount', 'Class'], simulate_creditcard)\n",
    "\n",
    "features_f = [f'V{i}' for i in range(1, 29)]\n",
    "X_f = StandardScaler().fit_transform(df_fraud[features_f])\n",
    "\n",
    "# Perform PCA\n",
    "pca_f = PCA()\n",
    "pca_f.fit(X_f)\n",
    "\n",
    "# Scree Plot\n",
    "plt.figure(figsize=(10, 5))\n",
    "plt.plot(range(1, 29), np.cumsum(pca_f.explained_variance_ratio_), marker='o', color='darkorange')\n",
    "plt.axhline(y=0.95, color='red', linestyle='--', label='95% Explained Variance')\n",
    "plt.title('PCA Scree Plot: Credit Card Fraud Features')\n",
    "plt.xlabel('Number of Components')\n",
    "plt.ylabel('Cumulative Variance Explained')\n",
    "plt.legend()\n",
    "plt.show()\n",
    "\n",
    "explained_variance_cum = np.cumsum(pca_f.explained_variance_ratio_)\n",
    "components_95 = np.argmax(explained_variance_cum >= 0.95) + 1\n",
    "print(f\"Number of principal components needed to explain 95% of variance: {components_95}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 19: PCA 2D Projection & Scatterplot"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "pca_2d = PCA(n_components=2)\n",
    "X_pca_2d = pca_2d.fit_transform(X_f)\n",
    "\n",
    "plt.figure(figsize=(10, 8))\n",
    "sns.scatterplot(x=X_pca_2d[:, 0], y=X_pca_2d[:, 1], hue=df_fraud['Class'], palette='Set1', alpha=0.7)\n",
    "plt.title('Fraud Cases Projected onto First 2 Principal Components')\n",
    "plt.xlabel('Principal Component 1 (PC1)')\n",
    "plt.ylabel('Principal Component 2 (PC2)')\n",
    "plt.legend(title='Class (0=Legit, 1=Fraud)')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 20: PCA on Diabetes & Random Forest Comparison"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "X_diab_scaled = StandardScaler().fit_transform(X_d)\n",
    "\n",
    "pca_d = PCA(n_components=5)\n",
    "X_diab_pca = pca_d.fit_transform(X_diab_scaled)\n",
    "\n",
    "# Loadings for PC1\n",
    "print(\"=== PC1 Feature Loadings ===\")\n",
    "pc1_loadings = pd.Series(pca_d.components_[0], index=X_d.columns).sort_values(ascending=False)\n",
    "print(pc1_loadings)\n",
    "\n",
    "# Rebuild Model using top 5 components\n",
    "X_train_pca, X_test_pca, y_train_pca, y_test_pca = train_test_split(X_diab_pca, y_d, test_size=0.2, random_state=42)\n",
    "rf_pca = RandomForestClassifier(random_state=42)\n",
    "rf_pca.fit(X_train_pca, y_train_pca)\n",
    "y_pred_pca = rf_pca.predict(X_test_pca)\n",
    "\n",
    "print(\"\\n=== Classifier Performance Comparison (Diabetes) ===\")\n",
    "print(f\"Accuracy with all features: {accuracy_score(y_test_d, y_pred_d):.4f}\")\n",
    "print(f\"Accuracy with top 5 PCA PCs: {accuracy_score(y_test_pca, y_pred_pca):.4f}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 🎨 EXERCISE 7: Cluster Analysis (Datasets 3, 7)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 21: Mall Customers K-Means (Elbow Method & 2D Plot)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Mall Customers (Dataset 3) - Expected columns: 'Annual Income (k$)', 'Spending Score (1-100)'\n",
    "df_mall = load_dataset(\"customers.csv\", ['Annual Income (k$)', 'Spending Score (1-100)'], simulate_customers)\n",
    "\n",
    "X_mall = df_mall[['Annual Income (k$)', 'Spending Score (1-100)']]\n",
    "X_mall_scaled = StandardScaler().fit_transform(X_mall)\n",
    "\n",
    "# Elbow Method\n",
    "wcss = []\n",
    "for k in range(1, 11):\n",
    "    kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init='auto')\n",
    "    kmeans.fit(X_mall_scaled)\n",
    "    wcss.append(kmeans.inertia_)\n",
    "\n",
    "plt.figure(figsize=(8, 4))\n",
    "plt.plot(range(1, 11), wcss, marker='o', color='purple')\n",
    "plt.title('The Elbow Method (Mall Customers)')\n",
    "plt.xlabel('Number of Clusters (K)')\n",
    "plt.ylabel('WCSS (Inertia)')\n",
    "plt.show()\n",
    "\n",
    "# Run K-Means with optimal clusters (K=5 is standard)\n",
    "optimal_k = 5\n",
    "kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init='auto')\n",
    "df_mall['Cluster'] = kmeans.fit_predict(X_mall_scaled)\n",
    "\n",
    "# Plot clusters\n",
    "plt.figure(figsize=(10, 8))\n",
    "sns.scatterplot(data=df_mall, x='Annual Income (k$)', y='Spending Score (1-100)', hue='Cluster', palette='tab10', s=100)\n",
    "plt.title('Mall Customer Segments')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 22: Spotify Audio Features Song Clusters"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "features_s = ['danceability', 'energy', 'valence', 'loudness']\n",
    "valid_s = [col for col in features_s if col in df_spotify.columns]\n",
    "\n",
    "if len(valid_s) > 1:\n",
    "    X_s = StandardScaler().fit_transform(df_spotify[valid_s].dropna())\n",
    "    km_spotify = KMeans(n_clusters=4, random_state=42, n_init='auto')\n",
    "    df_spotify['Song_Type_Cluster'] = km_spotify.fit_predict(X_s)\n",
    "    print(\"Spotify songs grouped into 4 distinct clusters successfully!\")\n",
    "    print(df_spotify.groupby('Song_Type_Cluster')[valid_s].mean())\n",
    "else:\n",
    "    print(\"Spotify dataset is placeholder; skipping song clustering.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 🛒 EXERCISE 8: Association Analysis (Dataset 4)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 23: Retail Market Basket Pivot Matrix"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Retail data (Dataset 4) - Expected columns: 'InvoiceNo', 'Description', 'Quantity', 'Country'\n",
    "df_retail = load_dataset(\"OnlineRetail.csv\", ['InvoiceNo', 'Description', 'Quantity', 'Country'], simulate_retail)\n",
    "\n",
    "# Filter UK & Remove cancellations\n",
    "df_uk = df_retail[(df_retail['Country'] == 'United Kingdom') & (df_retail['Quantity'] > 0)]\n",
    "\n",
    "# Pivot to basket matrix\n",
    "basket = df_uk.groupby(['InvoiceNo', 'Description'])['Quantity'].sum().unstack().reset_index().fillna(0).set_index('InvoiceNo')\n",
    "basket = (basket > 0).astype(int)\n",
    "\n",
    "display(basket.head())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Cell 24: Generate Association Rules (Apriori Model)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Find frequent itemsets\n",
    "min_supp = 0.05 if basket.shape[0] < 100 else 0.01\n",
    "frequent_itemsets = apriori(basket, min_support=min_supp, use_colnames=True)\n",
    "\n",
    "# Generate rules\n",
    "rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.3)\n",
    "\n",
    "# Display top 10 rules sorted by lift\n",
    "rules_sorted = rules.sort_values(by='lift', ascending=False).head(10)\n",
    "display(rules_sorted)\n",
    "\n",
    "print(\"\\n--- Business Recommendation based on Rule 1 ---\")\n",
    "if not rules_sorted.empty:\n",
    "    top_rule = rules_sorted.iloc[0]\n",
    "    print(f\"Top Rule: IF customer buys '{list(top_rule['antecedents'])[0]}', THEN they buy '{list(top_rule['consequents'])[0]}'.\")\n",
    "    print(f\"Lift Score: {top_rule['lift']:.2f}\")\n",
    "    print(f\"Recommendation: Place these items adjacent on the shelves or bundle them together in marketing promotions.\")\n",
    "else:\n",
    "    print(\"No rules were generated. Try decreasing 'min_support' or 'min_threshold' settings.\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

os.makedirs(r"A:\Data_Analytics_2.0\New Labs\Lab_17", exist_ok=True)
notebook_path = r"A:\Data_Analytics_2.0\New Labs\Lab_17\Lab17_Data_Analysis.ipynb"

with open(notebook_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1)

print(f"Created notebook successfully at {notebook_path}")
