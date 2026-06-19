import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import shutil

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix
from sklearn.datasets import load_iris, fetch_california_housing, load_digits
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# Directories
base_dir = r"a:\Data_Analytics_2.0\New Labs\Lab_21"
datasets_dir = os.path.join(base_dir, "Datasets")
art_dir = r"C:\Users\Khayy\.gemini\antigravity\brain\12887bb0-d76b-410e-a7b2-0adbe400b2e3"

os.makedirs(base_dir, exist_ok=True)
sns.set_theme(style="whitegrid")

# --- 1. Iris Confusion Matrix ---
iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
model_iris = LogisticRegression(max_iter=1000, random_state=42)
model_iris.fit(X_train_scaled, y_train)
y_pred = model_iris.predict(X_test_scaled)
cm_iris = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 5))
sns.heatmap(cm_iris, annot=True, fmt='d', cmap='Blues', xticklabels=iris.target_names, yticklabels=iris.target_names)
plt.title("Iris Species: Confusion Matrix Heatmap", fontsize=11, fontweight='bold')
plt.xlabel("Predicted Species")
plt.ylabel("Actual Species")
plt.savefig(os.path.join(base_dir, "Lab21_Iris_CM.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- 2. Titanic Feature Importances ---
df_titanic = pd.read_csv(os.path.join(datasets_dir, "titanic.csv"))
df_titanic.columns = [col.lower() for col in df_titanic.columns]
df_titanic['age'] = df_titanic['age'].fillna(df_titanic['age'].median())
df_titanic['embarked'] = df_titanic['embarked'].fillna(df_titanic['embarked'].mode()[0])
df_titanic['sex'] = df_titanic['sex'].map({'male': 0, 'female': 1})
features_titanic = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare']
X_t = df_titanic[features_titanic]
y_t = df_titanic['survived']
X_train_t, X_test_t, y_train_t, y_test_t = train_test_split(X_t, y_t, test_size=0.2, random_state=42)
model_t = DecisionTreeClassifier(max_depth=3, random_state=42)
model_t.fit(X_train_t, y_train_t)
importances_t = pd.Series(model_t.feature_importances_, index=features_titanic).sort_values(ascending=False)

plt.figure(figsize=(8, 4))
sns.barplot(x=importances_t.values, y=importances_t.index, palette='viridis')
plt.title("Titanic Decision Tree: Gini Feature Importances", fontsize=11, fontweight='bold')
plt.xlabel("Gini Importance Score")
plt.savefig(os.path.join(base_dir, "Lab21_Titanic_FI.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- 3. California Housing Predictions vs. Actual ---
housing = fetch_california_housing()
X_h = pd.DataFrame(housing.data, columns=housing.feature_names)
y_h = pd.Series(housing.target)
X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_h, y_h, test_size=0.2, random_state=42)
X_train_h_scaled = scaler.fit_transform(X_train_h)
X_test_h_scaled = scaler.transform(X_test_h)
model_h = LinearRegression()
model_h.fit(X_train_h_scaled, y_train_h)
y_pred_h = model_h.predict(X_test_h_scaled)

plt.figure(figsize=(8, 6))
plt.scatter(y_test_h, y_pred_h, alpha=0.1, color='teal')
plt.plot([y_test_h.min(), y_test_h.max()], [y_test_h.min(), y_test_h.max()], 'r--', lw=2)
plt.title("California Housing: Predicted vs. Actual House Values", fontsize=11, fontweight='bold')
plt.xlabel("Actual Median Value ($100k)")
plt.ylabel("Predicted Median Value ($100k)")
plt.savefig(os.path.join(base_dir, "Lab21_Housing_Reg.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- 4. Wine Quality Feature Importances ---
df_wine = pd.read_csv(os.path.join(datasets_dir, "winequality-red.csv"), sep=',')
df_wine.columns = [col.strip('"').replace(' ', '_') for col in df_wine.columns]
if 'quality' not in df_wine.columns:
    wine_cols = ['fixed_acidity', 'volatile_acidity', 'citric_acid', 'residual_sugar', 
                 'chlorides', 'free_sulfur_dioxide', 'total_sulfur_dioxide', 'density', 
                 'pH', 'sulphates', 'alcohol', 'quality']
    df_wine = pd.read_csv(os.path.join(datasets_dir, "winequality-red.csv"), sep=',', names=wine_cols, header=None)

df_wine['is_good'] = (df_wine['quality'] >= 6).astype(int)
X_w = df_wine.drop(columns=['quality', 'is_good'])
y_w = df_wine['is_good']
X_train_w, X_test_w, y_train_w, y_test_w = train_test_split(X_w, y_w, test_size=0.2, random_state=42)
X_train_w_scaled = scaler.fit_transform(X_train_w)
X_test_w_scaled = scaler.transform(X_test_w)
model_w = RandomForestClassifier(n_estimators=100, random_state=42)
model_w.fit(X_train_w_scaled, y_train_w)
importances_w = pd.Series(model_w.feature_importances_, index=X_w.columns).sort_values(ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(x=importances_w.values, y=importances_w.index, palette='magma')
plt.title("Wine Quality: Gini Feature Importances (Random Forest)", fontsize=11, fontweight='bold')
plt.xlabel("Gini Importance Score")
plt.savefig(os.path.join(base_dir, "Lab21_Wine_FI.png"), dpi=150, bbox_inches='tight')
plt.close()

# --- 5. MNIST Digits Confusion Matrix ---
digits = load_digits()
X_d, y_d = digits.data, digits.target
X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(X_d, y_d, test_size=0.2, random_state=42)
X_train_d_scaled = scaler.fit_transform(X_train_d)
X_test_d_scaled = scaler.transform(X_test_d)
model_d = SVC(kernel='rbf', C=1.0, random_state=42)
model_d.fit(X_train_d_scaled, y_train_d)
y_pred_d = model_d.predict(X_test_d_scaled)
cm_d = confusion_matrix(y_test_d, y_pred_d)

plt.figure(figsize=(10, 8))
sns.heatmap(cm_d, annot=True, fmt='d', cmap='Purples')
plt.title("MNIST Digits: Confusion Matrix (Support Vector Machine)", fontsize=11, fontweight='bold')
plt.xlabel("Predicted Digit Label")
plt.ylabel("Actual Digit Label")
plt.savefig(os.path.join(base_dir, "Lab21_Digits_CM.png"), dpi=150, bbox_inches='tight')
plt.close()

# Copy created PNGs to the artifacts directory
files_to_copy = ["Lab21_Iris_CM.png", "Lab21_Titanic_FI.png", "Lab21_Housing_Reg.png", "Lab21_Wine_FI.png", "Lab21_Digits_CM.png"]
for f in files_to_copy:
    src = os.path.join(base_dir, f)
    dst = os.path.join(art_dir, f)
    if os.path.exists(src):
        shutil.copyfile(src, dst)
        print(f"Successfully copied {f} to artifacts folder.")
