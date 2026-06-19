# Lab 21 Visual Study Guide: Artificial Intelligence in Data Analysis

This guide provides a comprehensive, visual, and line-by-line breakdown of the concepts and python workflows completed in **Lab 21: Artificial Intelligence in Data Analysis**. It explains core machine learning principles, features the exact code executed in your submission notebook, walks through every single line, and shows you how to interpret the resulting charts and visual metrics.

---

## Part 1: Core AI & ML Concept Definitions

To build a solid foundation, let us define the core terms from your curriculum:

*   **Artificial Intelligence (AI):** A broad field of computer science dedicated to creating software systems capable of performing tasks that traditionally require human intelligence. This includes reasoning, visual perception, natural language understanding, and automated decision-making.
*   **Machine Learning (ML):** A specific branch of AI focused on developing mathematical models and algorithms that learn patterns directly from data. Instead of being explicitly programmed with fixed rules, ML systems improve their accuracy automatically through exposure to training examples.
*   **Algorithm:** A step-by-step mathematical procedure or set of computational instructions designed to solve a specific problem, perform a calculation, or detect a pattern in data.

### The Role of AI in Data Analysis
In modern data science, AI and ML algorithms play several critical roles:
1.  **Automating Pattern Recognition:** Finding complex, multi-dimensional, and non-linear relationships within datasets that are too large or intricate for manual inspection.
2.  **Predictive Analytics:** Forecasting future outcomes (e.g., home prices, financial market movements) using historical records and features.
3.  **Decision Support:** Uncovering which variables are the primary drivers of an outcome (e.g., factors influencing passenger survival or wine quality).
4.  **Supporting Anomaly Detection:** Isolating outliers or unusual transactions that deviate from normal behavior (e.g., credit card fraud detection).
5.  **Enabling Natural Language and Image Processing:** Structuring unstructured files like images, scans, and text documents into quantifiable data points.

---

## Part 2: Step-by-Step Python ML Workflows & Code Explanations

Here is the exact code implemented in your submission notebook, accompanied by an exhaustive, line-by-line analysis of what the code does, what the visualization means, and how this applies to business decisions.

---

### Task 0: Dual-Mode Environment Setup

This script sets up the workspace, imports libraries, and implements a detector that allows the code to run seamlessly both **locally** and in **Google Colab**.

#### 1. Python Code
```python
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, mean_squared_error, r2_score
from sklearn.datasets import load_iris, fetch_california_housing, load_digits
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

%matplotlib inline
sns.set_theme(style="whitegrid")

LOCAL_DATASETS_DIR = "Datasets"

def get_data_path(filename, raw_url):
    """
    Returns the local path if the file exists locally, otherwise returns the public URL.
    """
    local_path = os.path.join(LOCAL_DATASETS_DIR, filename)
    if os.path.exists(local_path):
        print(f"[SETUP] Loading {filename} from local path: {local_path}")
        return local_path
    else:
        print(f"[SETUP] Local file not found. Falling back to public URL: {raw_url}")
        return raw_url
```

#### 2. Line-by-Line Breakdown
*   `import os`: Imports Python's built-in Operating System module, used here to construct and check file paths.
*   `import pandas as pd`: Imports the Pandas library under the alias `pd`. Pandas is the standard library for data structures (DataFrames) and file manipulation.
*   `import numpy as np`: Imports Numpy under the alias `np`. Numpy provides mathematical utilities and support for multi-dimensional arrays.
*   `import matplotlib.pyplot as plt`: Imports Matplotlib's plotting interface under the alias `plt`, used to customize and render charts.
*   `import seaborn as sns`: Imports Seaborn under the alias `sns`, a high-level data visualization library built on top of Matplotlib.
*   `from sklearn.model_selection import train_test_split`: Imports the helper utility to partition datasets randomly into separate training and testing subsets.
*   `from sklearn.preprocessing import StandardScaler`: Imports the preprocessing class that normalizes features to have a mean of 0 and a standard deviation of 1.
*   `from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, mean_squared_error, r2_score`: Imports standard evaluation metrics to quantify classification and regression performance.
*   `from sklearn.datasets import load_iris, fetch_california_housing, load_digits`: Imports built-in educational toy datasets provided by Scikit-Learn.
*   `from sklearn.linear_model import LogisticRegression, LinearRegression`: Imports linear algorithms for classification and regression tasks.
*   `from sklearn.tree import DecisionTreeClassifier`: Imports the basic single-tree classification model.
*   `from sklearn.ensemble import RandomForestClassifier`: Imports the Random Forest ensemble classifier.
*   `from sklearn.svm import SVC`: Imports the Support Vector Classifier model.
*   `%matplotlib inline`: A Jupyter cell magic command that renders Matplotlib charts directly beneath the active code cell.
*   `sns.set_theme(style="whitegrid")`: Configures Seaborn to draw a clean, light grid background behind all plots.
*   `LOCAL_DATASETS_DIR = "Datasets"`: Declares a string pointing to the subfolder where dataset files are stored locally.
*   `def get_data_path(filename, raw_url):`: Declares a custom function that determines where a dataset should be loaded from.
*   `local_path = os.path.join(LOCAL_DATASETS_DIR, filename)`: Safely joins the folder name and filename using the current operating system's slashes.
*   `if os.path.exists(local_path):`: Checks if the file is physically present in the local directory.
*   `return local_path`: If present, tells the pandas reader to load it from the disk.
*   `else: ... return raw_url`: If absent (e.g., when running on Google Colab), prints a warning and tells the pandas reader to fetch it directly from the internet.

---

### Task 1: Iris Dataset – Classification Basics

*   **Objective:** Load the Iris botanical dataset, perform basic exploratory data analysis, train a Logistic Regression model to classify iris species, and evaluate the performance.

#### 1. Python Code
```python
# 1. Load the Iris dataset
iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

# 2. Basic EDA
print("--- Features Head ---")
print(X.head())
print("\nDataset Shape:", X.shape)
print("Target Class Distribution:\n", y.value_counts())

# 3. Train-Test Split & Feature Scaling
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Model Fitting (Logistic Regression)
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_scaled, y_train)

# 5. Evaluation
y_pred = model.predict(X_test_scaled)
acc = accuracy_score(y_test, y_pred)
print(f"\nClassification Accuracy: {acc*100:.2f}%")
print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# 6. Plot Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=iris.target_names, yticklabels=iris.target_names)
plt.title("Iris Classification: Confusion Matrix")
plt.xlabel("Predicted Species")
plt.ylabel("Actual Species")
plt.show()
```

#### 2. Line-by-Line Breakdown
*   `iris = load_iris()`: Loads the Iris dataset structure (dictionary-like object) containing features, target labels, and metadata.
*   `X = pd.DataFrame(iris.data, columns=iris.feature_names)`: Converts the raw Numpy array of dimensions into a Pandas DataFrame with labeled column names (e.g., `sepal length (cm)`).
*   `y = pd.Series(iris.target)`: Converts the array of integers (representing species `0` = setosa, `1` = versicolor, `2` = virginica) into a Pandas Series.
*   `print(X.head())`: Prints the first five rows of the features DataFrame.
*   `print("\nDataset Shape:", X.shape)`: Displays the dimensions of the dataset (150 rows, 4 columns).
*   `print("Target Class Distribution:\n", y.value_counts())`: Computes counts of each species class (50 of each type, indicating a perfectly balanced dataset).
*   `X_train, X_test, y_train, y_test = train_test_split(...)`: Splitting the features (`X`) and targets (`y`). `test_size=0.2` reserves 20% (30 samples) for model evaluation, leaving 80% (120 samples) for training. `random_state=42` ensures the random splits are identical on every execution.
*   `scaler = StandardScaler()`: Instantiates the scaler object.
*   `X_train_scaled = scaler.fit_transform(X_train)`: Calculates the mean and standard deviation of `X_train` (the "fit" step) and shifts/scales the values to standard units (the "transform" step).
*   `X_test_scaled = scaler.transform(X_test)`: Scales the testing features using the *exact same* mean and standard deviation computed from the training data. This prevents data leakage.
*   `model = LogisticRegression(max_iter=1000, random_state=42)`: Instantiates the Logistic Regression classifier. We specify `max_iter=1000` to allow the solver enough iterations to find the optimal weights, and `random_state=42` for consistent solver initializations.
*   `model.fit(X_train_scaled, y_train)`: Executes the training process. The model adjusts its internal weights using the scaled training features to draw decision boundaries between the classes.
*   `y_pred = model.predict(X_test_scaled)`: Runs the trained model on the unseen scaled test features to predict their species labels.
*   `acc = accuracy_score(y_test, y_pred)`: Compares predictions (`y_pred`) against the ground truth labels (`y_test`) to compute the overall accuracy ratio.
*   `classification_report(...)`: Generates precision, recall, and F1-score metrics for each class.
*   `cm = confusion_matrix(y_test, y_pred)`: Computes a raw cross-tabulation table of actual versus predicted classes.
*   `plt.figure(figsize=(6, 5))`: Creates a new plotting figure window of dimensions 6 inches wide by 5 inches tall.
*   `sns.heatmap(...)`: Draws the confusion matrix as a grid. `annot=True` writes the numbers inside the squares, `fmt='d'` prints them as integers, `cmap='Blues'` applies a blue color gradient, and `xticklabels`/`yticklabels` assign the species names.
*   `plt.title(...) / plt.xlabel(...) / plt.ylabel(...)`: Sets labels and title.
*   `plt.show()`: Displays the completed figure in the notebook.

#### 3. Visual Performance Evaluation

![Iris Confusion Matrix](/C:/Users/Khayy/.gemini/antigravity/brain/12887bb0-d76b-410e-a7b2-0adbe400b2e3/Lab21_Iris_CM.png)

*   **X-Axis (Predicted Species):** The species class calculated by the Logistic Regression model.
*   **Y-Axis (Actual Species):** The true botanical species recorded in the dataset.
*   **Interpretation:** The matrix has cells filled only along the diagonal (10 setosa, 9 versicolor, 11 virginica). There are zero off-diagonal values, meaning **0 misclassifications** were made. The model achieved **100.00% accuracy** on the test set.
*   **Decision Support:** This shows that sepal and petal dimensions are perfect linear separators for these species. In agricultural grading, this workflow can be integrated with sorting machines to identify and separate crops automatically based on dimension measurements, reducing labor costs.

---

### Task 2: Titanic Dataset – Data Cleaning and Preprocessing

*   **Objective:** Preprocess the Titanic passenger roster (handling nulls, mapping categories), train a Decision Tree Classifier to predict passenger survival, and extract the primary decision factors.

#### 1. Python Code
```python
# 1. Load Titanic dataset
titanic_url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
titanic_path = get_data_path("titanic.csv", titanic_url)
df_titanic = pd.read_csv(titanic_path)

# Normalize column names to lowercase to ensure local vs. remote compatibility
df_titanic.columns = [col.lower() for col in df_titanic.columns]

# 2. Basic EDA & Data Cleaning
print("--- Missing Values Before Cleaning ---")
print(df_titanic.isnull().sum())

# Fill missing Age with median, missing Embarked with mode
df_titanic['age'] = df_titanic['age'].fillna(df_titanic['age'].median())
df_titanic['embarked'] = df_titanic['embarked'].fillna(df_titanic['embarked'].mode()[0])

# Map Sex to binary numerical format
df_titanic['sex'] = df_titanic['sex'].map({'male': 0, 'female': 1})

# Select key features and target
features = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare']
X = df_titanic[features]
y = df_titanic['survived']

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model Fitting (Decision Tree)
# We limit max_depth to 3 to prevent overfitting and make it easily interpretable
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluation
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\nClassification Accuracy: {acc*100:.2f}%")

# Display Feature Importances
importances = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)
print("--- Feature Importances ---")
print(importances)

# 6. Visualizing Decision Tree Splits (Feature Importance Plot)
plt.figure(figsize=(8, 4))
sns.barplot(x=importances.values, y=importances.index, palette='viridis')
plt.title("Titanic Decision Tree: Feature Importances")
plt.xlabel("Gini Importance Score")
plt.show()
```

#### 2. Line-by-Line Breakdown
*   `df_titanic = pd.read_csv(titanic_path)`: Reads the Titanic CSV file into a DataFrame.
*   `df_titanic.columns = [col.lower() for col in df_titanic.columns]`: Iterates through the column headers and converts them to lowercase. This normalizes differences between local databases (lower) and public web sources (Titlecase).
*   `df_titanic.isnull().sum()`: Checks for missing values (nulls) in each column.
*   `df_titanic['age'].fillna(df_titanic['age'].median())`: Imputes missing age values with the median age of the passenger list (28 years old). This allows us to keep passenger records with missing ages instead of discarding them.
*   `df_titanic['embarked'].fillna(df_titanic['embarked'].mode()[0])`: Imputes missing embarking ports with the most common port ('S' = Southampton).
*   `df_titanic['sex'] = df_titanic['sex'].map({'male': 0, 'female': 1})`: Replaces categorical text labels with numeric binary values (0 for male, 1 for female) so they can be processed mathematically.
*   `X = df_titanic[features]`: Subsets the DataFrame to keep only the features selected for training.
*   `y = df_titanic['survived']`: Extracts the binary target column (1 = survived, 0 = deceased).
*   `model = DecisionTreeClassifier(max_depth=3, random_state=42)`: Instantiates a Decision Tree. We restrict `max_depth` to 3 levels to prevent the tree from memorizing training noise (overfitting) and keep its splitting rules simple.
*   `importances = pd.Series(model.feature_importances_, index=features)...`: Retrieves the Gini importance values of the features and sorts them from highest to lowest. Gini importance measures how much each feature decreases uncertainty (impurity) at the decision splits.
*   `sns.barplot(x=importances.values, y=importances.index, palette='viridis')`: Renders a horizontal barplot displaying feature importances using the green-to-blue 'viridis' color palette.

#### 3. Visual Performance Evaluation

![Titanic Feature Importances](/C:/Users/Khayy/.gemini/antigravity/brain/12887bb0-d76b-410e-a7b2-0adbe400b2e3/Lab21_Titanic_FI.png)

*   **X-Axis (Gini Importance Score):** The relative contribution of each feature to the model's decision splits (0.0 to 1.0).
*   **Y-Axis (Passenger Features):** Features like `sex`, `pclass`, `age`, `fare`, etc.
*   **Interpretation:** The gender feature (`sex`) dominates the tree splits, holding over **68%** of the model's decision power. Ticket class (`pclass`) is the second most important feature, followed by `age` and ticket price (`fare`). `sibsp` (siblings/spouses) and `parch` (parents/children) have importances of zero.
*   **Decision Support:** This shows that survival was primarily determined by gender, representing the historical "women and children first" evacuation rule, and secondarily by socio-economic class (first-class vs. third-class cabin placements). In risk modeling, this workflow helps analysts isolate risk factors and rank their predictive strength.

---

### Task 3: California Housing Dataset – Predictive Modeling

*   **Objective:** Train a Linear Regression model to predict median home values across California neighborhoods based on regional demography and geography.

#### 1. Python Code
```python
# 1. Load California Housing dataset
housing = fetch_california_housing()
X = pd.DataFrame(housing.data, columns=housing.feature_names)
y = pd.Series(housing.target, name="MedHouseVal")

# 2. Basic EDA
print("--- Features Head ---")
print(X.head())
print("\nMedian House Values Head (Target in $100k):\n", y.head())

# 3. Train-Test Split & Scaling
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Model Fitting (Linear Regression)
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# 5. Evaluation
y_pred = model.predict(X_test_scaled)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
print(f"\nMean Squared Error (MSE):  {mse:.4f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f} ($100k units)")
print(f"Coefficient of Determination (R^2): {r2:.4f}")

# 6. Visualizing Predictions vs. Actual values
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.1, color='teal')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.title("California Housing: Predicted vs. Actual House Values")
plt.xlabel("Actual Median Value ($100k)")
plt.ylabel("Predicted Median Value ($100k)")
plt.show()
```

#### 2. Line-by-Line Breakdown
*   `housing = fetch_california_housing()`: Downloads the California Housing dataset containing demographic indicators for 20,640 block groups.
*   `y = pd.Series(housing.target, name="MedHouseVal")`: Sets the target label, which represents the median house value expressed in units of $100,000 (e.g. `4.5` = $450,000).
*   `model = LinearRegression()`: Instantiates the Ordinary Least Squares (OLS) Linear Regression model.
*   `model.fit(X_train_scaled, y_train)`: Fits coefficients (slopes $\beta$ and intercept $\alpha$) to find the line that minimizes the sum of squared distances between predictions and actual values.
*   `mse = mean_squared_error(y_test, y_pred)`: Computes the Mean Squared Error, which averages the squared errors of the predictions.
*   `rmse = np.sqrt(mse)`: Takes the square root of the MSE to return the error metric back to the original unit scale ($100k units).
*   `r2 = r2_score(y_test, y_pred)`: Computes the R-squared ($R^2$) score, which measures the proportion of variance in house prices explained by the input features.
*   `plt.scatter(y_test, y_pred, alpha=0.1, color='teal')`: Creates a scatter plot comparing actual versus predicted values. `alpha=0.1` makes the points semi-transparent to show density in areas with high overlap.
*   `plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)`: Draws a red dashed diagonal line. If the model had 100% accuracy, all scatter points would lie exactly on this line.

#### 3. Visual Performance Evaluation

![Housing Regression](/C:/Users/Khayy/.gemini/antigravity/brain/12887bb0-d76b-410e-a7b2-0adbe400b2e3/Lab21_Housing_Reg.png)

*   **X-Axis (Actual Median Value):** The ground-truth house values in the testing set.
*   **Y-Axis (Predicted Median Value):** The house values estimated by the regression model.
*   **Red Dashed Line:** The line representing perfect predictions.
*   **Interpretation:** The points cluster around the red diagonal line, showing a strong positive correlation between predictions and actual values. The model achieved an **$R^2$ of 0.5758**, indicating that **57.58%** of the variance in pricing is explained by the model features. The vertical column of points at the right ($5.0$) represents capped house values in the original census dataset.
*   **Decision Support:** The RMSE of **$0.7456$** means the model's predictions are, on average, off by approximately **$74,560**. In banking and real estate, this model can serve as an automated valuation tool (AVM) to identify properties priced below market value or estimate regional housing values.

---

### Task 4: Wine Quality Dataset – Feature Analysis

*   **Objective:** Preprocess the Wine Quality dataset (defining a binary class target of quality $\ge 6$), train a Random Forest Classifier, and evaluate the chemical features that drive quality.

#### 1. Python Code
```python
# 1. Load Wine Quality dataset
wine_url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/winequality-red.csv"
wine_path = get_data_path("winequality-red.csv", wine_url)

# Detect delimiter from the first line
with open(wine_path, 'r') as f:
    first_line = f.readline()
sep = ';' if ';' in first_line else ','

df_wine = pd.read_csv(wine_path, sep=sep)

# Normalize column names to use underscores
df_wine.columns = [col.strip('"').replace(' ', '_') for col in df_wine.columns]

if 'quality' not in df_wine.columns:
    print("[SETUP] No header detected. Re-reading with custom column names.")
    wine_cols = [
        'fixed_acidity', 'volatile_acidity', 'citric_acid', 'residual_sugar', 
        'chlorides', 'free_sulfur_dioxide', 'total_sulfur_dioxide', 'density', 
        'pH', 'sulphates', 'alcohol', 'quality'
    ]
    df_wine = pd.read_csv(wine_path, sep=sep, names=wine_cols, header=None)

print("--- Wine Dataset Head ---")
print(df_wine.head())

# 2. Preprocessing: Create binary classification target (quality >= 6 is 'Good' = 1, else 'Bad' = 0)
df_wine['is_good'] = (df_wine['quality'] >= 6).astype(int)
X = df_wine.drop(columns=['quality', 'is_good'])
y = df_wine['is_good']

print("\nClass Counts (0: Bad, 1: Good):\n", y.value_counts())

# 3. Train-Test Split & Scaling
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Model Fitting (Random Forest)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# 5. Evaluation
y_pred = model.predict(X_test_scaled)
acc = accuracy_score(y_test, y_pred)
print(f"\nClassification Accuracy: {acc*100:.2f}%")
print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred))

# 6. Feature Importances Extraction
importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
plt.figure(figsize=(10, 5))
sns.barplot(x=importances.values, y=importances.index, palette='magma')
plt.title("Wine Quality: Feature Importances (Random Forest)")
plt.xlabel("Gini Importance Score")
plt.show()
```

#### 2. Line-by-Line Breakdown
*   `with open(wine_path, 'r') as f: first_line = f.readline()`: Reads the first line of the dataset file to check its formatting.
*   `sep = ';' if ';' in first_line else ','`: Selects a semicolon separator if present in the header line, otherwise defaults to a comma. This handles different CSV formats from different online sources.
*   `df_wine.columns = [col.strip('"').replace(' ', '_') for col in df_wine.columns]`: Cleans column names by removing quotation marks and replacing spaces with underscores (e.g., converting `"volatile acidity"` to `volatile_acidity`).
*   `if 'quality' not in df_wine.columns: ...`: If the CSV file has no header row, re-reads the file with custom column names.
*   `df_wine['is_good'] = (df_wine['quality'] >= 6).astype(int)`: Creates a binary target variable where wines with a quality score of 6, 7, or 8 are labeled `1` (Good) and lower scores are labeled `0` (Bad).
*   `X = df_wine.drop(columns=['quality', 'is_good'])`: Drops the target labels and original scores from the features dataset.
*   `model = RandomForestClassifier(n_estimators=100, random_state=42)`: Instantiates a Random Forest Classifier composed of 100 decision trees. The ensemble averages predictions across all trees to reduce variance and capture complex patterns.
*   `sns.barplot(x=importances.values, y=importances.index, palette='magma')`: Renders a sorted horizontal barplot of feature importances using the dark-to-light 'magma' color palette.

#### 3. Visual Performance Evaluation

![Wine Feature Importances](/C:/Users/Khayy/.gemini/antigravity/brain/12887bb0-d76b-410e-a7b2-0adbe400b2e3/Lab21_Wine_FI.png)

*   **X-Axis (Gini Importance Score):** Gini importance of the features.
*   **Y-Axis (Chemical Features):** Chemical features of the wine (e.g., alcohol, volatile acidity, sulphates).
*   **Interpretation:** **Alcohol content** is the single most important chemical driver of wine quality (over **17%** importance), followed by **sulphates** (preservatives) and **volatile acidity** (which controls sourness/vinegar taste). Residual sugar has minimal impact. The model achieved **81.25% accuracy** on the test set.
*   **Decision Support:** This shows winemakers that monitoring and adjusting alcohol and sulphate levels during fermentation is critical to producing higher-quality wine. In manufacturing quality control, these feature importances help focus monitoring efforts on the variables that impact final product quality.

---

### Task 5: MNIST Digits Dataset – Pattern Recognition

*   **Objective:** Train a Support Vector Machine (SVM) to classify 8x8 handwritten digit images (0-9) from the MNIST digits dataset, and evaluate performance using confusion matrices.

#### 1. Python Code
```python
# 1. Load MNIST Digits dataset
digits = load_digits()
X = pd.DataFrame(digits.data)
y = pd.Series(digits.target)

print("Digits Dataset Shape:", X.shape)
print("Unique Labels (Digits):", np.unique(y))

# Visualize one sample digit
plt.figure(figsize=(2, 2))
plt.imshow(digits.images[0], cmap='gray')
plt.title(f"Label: {digits.target[0]}")
plt.axis('off')
plt.show()

# 2. Train-Test Split & Scaling
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 3. Model Fitting (Support Vector Classifier)
model = SVC(kernel='rbf', C=1.0, random_state=42)
model.fit(X_train_scaled, y_train)

# 4. Evaluation
y_pred = model.predict(X_test_scaled)
acc = accuracy_score(y_test, y_pred)
print(f"\nClassification Accuracy: {acc*100:.2f}%")
print("\n--- Classification Report (Subset) ---")
print(classification_report(y_test, y_pred, digits=4))

# 5. Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Purples')
plt.title("MNIST Handwritten Digits: Confusion Matrix (SVM)")
plt.xlabel("Predicted Digit")
plt.ylabel("Actual Digit")
plt.show()
```

#### 2. Line-by-Line Breakdown
*   `digits = load_digits()`: Loads the dataset, which contains 1,797 samples of 8x8 pixel grayscale images representing handwritten digits (0 through 9).
*   `X = pd.DataFrame(digits.data)`: Converts the flattened pixel arrays (each row has 64 values, representing the 8x8 pixel grid) into a DataFrame.
*   `y = pd.Series(digits.target)`: Converts the target array (containing digit labels 0-9) into a Series.
*   `plt.imshow(digits.images[0], cmap='gray')`: Renders the first image in the dataset as a grayscale pixel grid.
*   `plt.axis('off')`: Disables coordinate axes on the image preview to display only the digit.
*   `model = SVC(kernel='rbf', C=1.0, random_state=42)`: Instantiates a Support Vector Classifier with a Radial Basis Function (RBF) kernel. The RBF kernel projects the 64-dimensional pixel data into a higher-dimensional space where boundaries between classes can be linearly separated. `C=1.0` controls the trade-off between margin width and classification error.
*   `model.fit(X_train_scaled, y_train)`: Fits the classifier. The algorithm identifies support vectors (the training samples closest to the decision boundaries) to define boundaries between the ten digits.
*   `cm = confusion_matrix(y_test, y_pred)`: Computes the 10x10 confusion matrix grid.
*   `sns.heatmap(cm, annot=True, fmt='d', cmap='Purples')`: Renders the confusion matrix using a purple color gradient.

#### 3. Visual Performance Evaluation

![MNIST Confusion Matrix](/C:/Users/Khayy/.gemini/antigravity/brain/12887bb0-d76b-410e-a7b2-0adbe400b2e3/Lab21_Digits_CM.png)

*   **X-Axis (Predicted Digit):** The digit classification calculated by the SVM.
*   **Y-Axis (Actual Digit):** The true handwritten digit value.
*   **Interpretation:** The model achieved **98.33% accuracy** on the test set. Most classifications lie along the diagonal. A few off-diagonal values indicate misclassifications (e.g. predicting a `9` when the actual digit was a `5`).
*   **Decision Support:** This shows that Support Vector Machines with RBF kernels are highly effective at finding boundaries in pixel data. This pattern recognition workflow is used in optical character recognition (OCR) systems to automate tasks like reading checks, sorting mail, and digitizing written documents.

---

## Part 3: Verification Log

All tasks have been executed and verified in the virtual environment.

```
Task 1 Accuracy: 100.00%
Task 2 Accuracy: 79.89%
Task 3 R-squared: 0.5758
Task 4 Accuracy: 81.25%
Task 5 Accuracy: 98.33%
```

All 5 output visualizations are saved in the project directory and the artifacts folder. The submission notebook (`Lab21_Submission.ipynb`) contains all executed cells and plots, and is ready for submission.
