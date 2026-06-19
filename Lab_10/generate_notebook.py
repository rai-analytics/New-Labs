import json

notebook = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Lab 10: Advanced Data Cleaning and Validation\n",
    "**Student:** Rai Analytics  \n",
    "**Focus:** Advanced Imputation, Regex Title Extraction, and Pandera Schema Validation"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Install Pandera validation library\n",
    "!pip install pandera scikit-learn -q\n",
    "\n",
    "# 2. Import standard data stack\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "import re\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "from sklearn.impute import KNNImputer\n",
    "\n",
    "print(\"Environment setup complete! All advanced libraries loaded.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 1: Import and Explore\n",
    "In this section, we ingest the dirty dataset and perform structural profiling."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load the raw dirty dataset\n",
    "# Note: In Colab, you can upload titanic_dirty.csv to your file tab or use your custom path\n",
    "df = pd.read_csv('Datasets/titanic_dirty.csv')\n",
    "\n",
    "# Display basic structural dimensions\n",
    "print(\"--- Dataset Shape ---\")\n",
    "print(df.shape)\n",
    "\n",
    "# View data types and non-null counts\n",
    "print(\"\\n--- Structural Information ---\")\n",
    "df.info()\n",
    "\n",
    "# Summary statistics for numerical columns\n",
    "print(\"\\n--- Numerical Data Summary ---\")\n",
    "print(df.describe())\n",
    "\n",
    "# Check unique values in categorical columns to identify casing errors\n",
    "print(\"\\n--- Unique Categories in 'Sex' ---\")\n",
    "print(df['Sex'].unique())\n",
    "\n",
    "print(\"\\n--- Unique Categories in 'Embarked' ---\")\n",
    "print(df['Embarked'].unique())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 2: Handle Missing Values\n",
    "We calculate missing data percentages, drop high-null columns (>40%), and run advanced KNN Imputation for Age and Fare."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Calculate missing value percentages\n",
    "null_percentages = (df.isnull().sum() / len(df)) * 100\n",
    "print(\"--- Initial Null Percentages ---\")\n",
    "print(null_percentages.sort_values(ascending=False))\n",
    "\n",
    "# 2. Drop columns with > 40% missing data (Cabin has 65% nulls)\n",
    "df = df.drop(columns=['Cabin'])\n",
    "\n",
    "# 3. Impute missing categorical ports (Embarked) using Mode\n",
    "emb_mode = df['Embarked'].mode()[0]\n",
    "df['Embarked'] = df['Embarked'].fillna(emb_mode)\n",
    "\n",
    "# 4. Perform Advanced KNN Imputation for Age & Fare (n_neighbors=5)\n",
    "print(\"\\nNull counts before KNN Imputation:\")\n",
    "print(df[['Age', 'Fare']].isnull().sum())\n",
    "\n",
    "numerical_cols = ['Pclass', 'Age', 'SibSp', 'Parch', 'Fare']\n",
    "imputer = KNNImputer(n_neighbors=5)\n",
    "df[numerical_cols] = imputer.fit_transform(df[numerical_cols])\n",
    "\n",
    "print(\"\\nNull counts after KNN Imputation:\")\n",
    "print(df[['Age', 'Fare']].isnull().sum())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 3: Handle Duplicates and Inconsistent Formatting\n",
    "Here we isolate exact duplicates and standardize inconsistent string capitalization."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Detect and count duplicate passenger rows (excluding PassengerId)\n",
    "duplicate_mask = df.duplicated(subset=['Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])\n",
    "print(f\"Total duplicate rows identified: {duplicate_mask.sum()}\")\n",
    "\n",
    "# 2. Drop duplicates and reset index\n",
    "df = df[~duplicate_mask].reset_index(drop=True)\n",
    "print(f\"Dataset shape after duplicate removal: {df.shape}\")\n",
    "\n",
    "# 3. Standardize capitalization and strip extra spacing\n",
    "df['Sex'] = df['Sex'].astype(str).str.strip().str.capitalize()\n",
    "df['Embarked'] = df['Embarked'].astype(str).str.strip()\n",
    "\n",
    "print(\"\\nCleaned unique Sex categories:\", df['Sex'].unique())\n",
    "print(\"Cleaned unique Embarked categories:\", df['Embarked'].unique())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 4: Handle Special Characters and Strings\n",
    "We clean special characters from names using regex and extract passenger professional titles."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Strip custom special punctuation symbols (!, *, $) from Name\n",
    "df['Name'] = df['Name'].str.replace(r'[^a-zA-Z0-9\\s.,]', '', regex=True).str.strip()\n",
    "\n",
    "# 2. Extract Title from Name using regular expressions\n",
    "df['Title'] = df['Name'].str.extract(r',\\s*([A-Za-z]+)\\.', expand=False)\n",
    "\n",
    "# 3. Group rare professional titles to avoid sparse category issues\n",
    "rare_titles = ['Dr', 'Rev', 'Noble']\n",
    "df['Title'] = df['Title'].replace(rare_titles, 'Rare')\n",
    "df['Title'] = df['Title'].fillna('Mr')\n",
    "\n",
    "print(\"--- Extracted and Consolidated Passenger Titles ---\")\n",
    "print(df['Title'].value_counts())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 5: Validate Data and Outliers\n",
    "We remove numerical outliers using the IQR boundary rule, enforce value ranges, and run automated schema validation checks."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Filter out extreme Age outliers using the Interquartile Range (IQR) method\n",
    "Q1 = df['Age'].quantile(0.25)\n",
    "Q3 = df['Age'].quantile(0.75)\n",
    "IQR = Q3 - Q1\n",
    "lower_bound = Q1 - 1.5 * IQR\n",
    "upper_bound = Q3 + 1.5 * IQR\n",
    "\n",
    "df = df[(df['Age'] >= 0) & (df['Age'] <= 100)]\n",
    "df = df[(df['Age'] >= lower_bound) & (df['Age'] <= upper_bound)]\n",
    "\n",
    "# 2. Enforce logical bounds (Fares must be non-negative)\n",
    "df = df[df['Fare'] >= 0]\n",
    "print(f\"Shape after outlier & range validations: {df.shape}\")\n",
    "\n",
    "# 3. Programmatic schema checks using Pandera\n",
    "import pandera as pa\n",
    "schema = pa.DataFrameSchema({\n",
    "    \"Survived\": pa.Column(int, checks=pa.Check.isin([0, 1])),\n",
    "    \"Pclass\": pa.Column(float, checks=pa.Check.isin([1.0, 2.0, 3.0])),\n",
    "    \"Sex\": pa.Column(str, checks=pa.Check.isin([\"Male\", \"Female\"])),\n",
    "    \"Age\": pa.Column(float, checks=pa.Check.in_range(0, 100)),\n",
    "    \"Fare\": pa.Column(float, checks=pa.Check.greater_than_or_equal_to(0)),\n",
    "    \"Embarked\": pa.Column(str, checks=pa.Check.isin([\"S\", \"C\", \"Q\"]))\n",
    "})\n",
    "\n",
    "try:\n",
    "    schema.validate(df, lazy=True)\n",
    "    print(\"\\nSTATUS: DATA IS CLEAN! Automated schema checks passed perfectly.\")\n",
    "except pa.errors.SchemaErrors as err:\n",
    "    print(\"\\nSCHEMA VALIDATION FAILED:\")\n",
    "    print(err)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Part 6: Save and Visualize Data\n",
    "In this final section, we save our cleaned, validated records and plot before-and-after heatmaps."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Export cleaned dataset to CSV\n",
    "df.to_csv('Datasets/clean_titanic.csv', index=False)\n",
    "print(\"Saved cleaned records to Datasets/clean_titanic.csv successfully!\")\n",
    "\n",
    "# 2. Visualize missing values before vs. after cleaning\n",
    "fig, axes = plt.subplots(1, 2, figsize=(15, 5))\n",
    "\n",
    "# Load original raw data to draw comparison heatmap\n",
    "dirty_df = pd.read_csv('Datasets/titanic_dirty.csv')\n",
    "sns.heatmap(dirty_df.isnull(), cbar=False, cmap='viridis', ax=axes[0])\n",
    "axes[0].set_title('Original Dirty Dataset (Yellow shows Nulls)')\n",
    "\n",
    "# Cleaned data heatmap\n",
    "sns.heatmap(df.isnull(), cbar=False, cmap='viridis', ax=axes[1])\n",
    "axes[1].set_title('Final Cleaned Dataset (No Nulls)')\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

with open(r'a:\Data Analytics 2_0\New Labs\Lab_10\Lab_10_Notebook.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print("=== IPYNB Notebook generated successfully! ===")
