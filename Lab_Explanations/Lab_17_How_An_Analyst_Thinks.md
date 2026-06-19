# Lab 17 Explained: The 8 Types of Data Analysis
**Lab:** Types of Data Analysis (Descriptive to Prescriptive, PCA, Clustering, Association)
**Purpose of this file:** Not to give you code. To teach you the *thinking pattern* and the *business intuition* behind every type of analysis in this lab.

---

## 🗺️ The Analyst's Roadmap: 8 Types of Analytics

Many students see this lab as a random list of exercises. A data analyst sees it as a **maturity curve**. As you move from Exercise 1 to 8, you are moving from simply describing the past to actively dictating the future.

```mermaid
graph TD
    A[Descriptive: What happened?] --> B[Diagnostic: Why did it happen?]
    B --> C[Hypothesis Testing: Is this real or a fluke?]
    C --> D[Predictive: What will happen next?]
    D --> E[Prescriptive: What should we do about it?]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#bfb,stroke:#333,stroke-width:2px
    style D fill:#fbb,stroke:#333,stroke-width:2px
    style E fill:#fdd,stroke:#333,stroke-width:4px
```

Let's break down the analyst's thinking pattern for each exercise.

---

## 📊 EXERCISE 1: Descriptive Analysis (Titanic, Spotify, Happiness)
> **The Real Question:** *"How can I summarize this mountain of numbers so a human brain can understand it in 5 seconds?"*

Most students write `.describe()` and copy the table. An analyst looks at the shape and skewness to find the **story**.

### 1. The Titanic Age Distribution (Skewness & Kurtosis)
* **What you see:** A right-skewed histogram of ages.
* **How an analyst interprets it:** 
  * **Right Skew (Positive Skew):** Means the tail is pulled to the right (older ages), but the bulk of passengers are concentrated on the left (younger ages, infants, and young adults).
  * **Business/Historical Context:** This wasn't a cruise of retirees. It was a transport ship filled with young working-class immigrants and families looking to start a new life. 
  * **Rule of Thumb:** 
    * **Mean > Median:** Right-skewed (bulk of data on the left, high outliers pulling the mean up).
    * **Mean < Median:** Left-skewed (bulk of data on the right, low outliers pulling the mean down).

### 2. Spotify Audio Features Heatmap
* **What you see:** Strong positive correlation between `loudness` and `energy`, but negative correlation between `acousticness` and `energy`.
* **How an analyst interprets it:** 
  * **Loudness & Energy (~0.7+):** High-energy songs are physically louder (compressed dynamic range, heavy beats).
  * **Acousticness & Energy (-0.6+):** Acoustic instruments (pianos, acoustic guitars) are associated with softer, calmer music. 
  * **Business Application:** Spotify’s recommendation engine uses these correlations to create playlists. If you're listening to a high-energy workout playlist, it won't queue up a quiet acoustic ballad next.

### 3. World Happiness: What Descriptive Statistics CANNOT Tell You
* **The Trap:** Looking at the average happiness score of 5.5 and sorting by the top 20.
* **The Analyst's Insight:** Descriptive stats only tell you **what** the data is, not **why** it is that way, nor how it is distributed internally.
  * It doesn't tell you the **causality** (Does GDP *cause* happiness, or does happy, healthy people *cause* GDP growth?).
  * It hides **inequality** (A country could have a high average score, but a huge gap between the rich and poor where half the population is miserable).

---

## 🔍 EXERCISE 2: Diagnostic Analysis (Heart Disease, Shipping)
> **The Real Question:** *"Why did this happen? What is driving the target outcome?"*

Diagnostic analysis moves beyond summaries to look for **relationships and root causes**.

### 1. Heart Disease Boxplots
* **What you see:** Boxplots comparing `chol` (cholesterol) and `age` across `target` (disease vs. no disease).
* **How an analyst interprets it:**
  * Look at the **overlap** of the boxes. If the boxes overlap completely, the variable is a weak discriminator. If the boxes are shifted away from each other, it's a strong diagnostic predictor.
  * In the heart disease dataset, the age of patients with heart disease is often shifted higher or has distinct quartiles compared to healthy individuals, making it a stronger predictor than cholesterol alone (which can be high in healthy individuals too due to genetics/diet).

### 2. E-Commerce Late Deliveries
* **What you see:** A countplot showing deliveries by warehouse block and product importance.
* **How an analyst interprets it:**
  * Instead of saying "orders are late," look at the proportion. Warehouse Block F handles the most shipments, making it a natural bottleneck.
  * Product importance shows that even "High Importance" items are arriving late at a similar rate to low-importance ones. 
  * **Diagnostic Conclusion:** The warehouse priority system is broken. Low and high-importance items are being treated with the same queue logic.

---

## 🧪 EXERCISE 3: Hypothesis Testing (Is it Real or a Fluke?)
> **The Real Question:** *"Is the difference I see in my sample a real phenomenon in the population, or did I just get lucky/unlucky with my random sample?"*

Students get bogged down in formulas. Analysts focus on the **p-value decision rule**.

```
If p-value < 0.05:
   "The pattern is too strong to be a fluke. Reject H0 (something real is happening)."
Else:
   "The pattern could easily be random noise. Fail to reject H0 (nothing to see here)."
```

### The Three Scenarios:
1. **Independent t-Test (Cholesterol vs. Heart Disease):**
   * **$H_0$ (Null):** There is no difference in mean cholesterol between patients with and without heart disease.
   * **$H_1$ (Alternate):** There is a significant difference.
   * **The Result:** Often, the p-value is greater than 0.05, meaning we fail to reject $H_0$. Cholesterol levels alone are not statistically different between the two groups in this sample!
2. **Pearson Correlation (GDP vs. Happiness):**
   * **$H_0$:** There is zero linear correlation.
   * **The Result:** $p < 0.001$. We reject $H_0$. Higher GDP per capita is strongly and significantly correlated with higher happiness scores.
3. **Chi-Square Test (Titanic Survival vs. Class):**
   * **$H_0$:** Survival and passenger class are completely independent.
   * **The Result:** $p \approx 0.000$. We reject $H_0$. Class and survival are highly dependent. "Women and children first" applied, but "First class first" was also a reality.

---

## 📈 EXERCISE 4: Predictive Analysis (Titanic, House Prices, Diabetes)
> **The Real Question:** *"Can I use what happened in the past to build a mathematical formula that predicts what will happen to a new, unseen case?"*

Here, we divide tasks into **Classification** (predicting a category like Survived/Died) and **Regression** (predicting a continuous number like SalePrice).

### The Toolkit:
* **Logistic Regression (Titanic):** Outputs a *probability* between 0 and 1. If probability > 0.5, we classify as Survived.
* **Linear Regression (House Prices):** Finds the line of best fit. 
  * **R-squared ($R^2$):** Explains the percentage of variance. If $R^2 = 0.75$, it means 75% of the variation in house prices is explained by our 4 variables (area, quality, garage, basement). The other 25% is noise or other features.
  * **RMSE:** Tells you, on average, how many dollars off your predictions are.
* **Random Forest (Diabetes):** An ensemble of decision trees. It is great because it doesn't assume linear relationships and gives us **Feature Importance** (shows which columns split the data most cleanly).

---

## 💡 EXERCISE 5: Prescriptive Analysis (How to Optimize)
> **The Real Question:** *"Now that I can predict outcomes, what actions should I take to get the best result?"*

Prescriptive analytics is where data science meets business strategy.

### 1. Sensitivity Analysis (House Prices)
* **The Question:** *"If a homeowner has $15,000 to spend on renovations, where should they spend it?"*
* **The Simulation:** By increasing `OverallQual` by 1 point in our model and keeping other features constant, we see a predicted price lift (e.g., +$22,000). By doing the same for `GarageCars` (+1 car garage = +$15,000), we can tell the homeowner: **Invest in quality finishes (remodel the kitchen), not adding a garage space.**

### 2. Operational Rules (Shipping Memo)
* **The Rule:** *"IF Cost of Product > $200, THEN flag as priority."*
* **The Evaluation:** We run this rule on past data and see its **Precision** (e.g., 60% of flagged orders were actually late). 
* **The Recommendation:** We can prescribe that the shipping manager route all flagged orders to express carriers, bypassing the standard bottleneck warehouse queue.

---

## 🧬 EXERCISE 6: Principal Component Analysis (Information Compression)
> **The Real Question:** *"I have 30 columns. My model is slow, complex, and overfitting. How can I compress these 30 columns into 5 new components without losing the underlying story?"*

PCA is like converting a high-resolution raw image into a compressed JPEG. The file size is 10x smaller, but you can still see exactly what's in the photo.

* **The Scree Plot:** Plots the cumulative variance. You look for the "elbow" or the point where the line crosses **95%**. This tells you: *"You can throw away the other 23 columns. These 5 components hold 95% of the information."*
* **PC1 Loadings:** Tells you what the new compressed component actually represents. If PC1 has high positive loadings for `Glucose`, `BMI`, and `Age`, PC1 represents **"General Metabolic Risk Factors."**
* **The Trade-Off:** Accuracy drops slightly when using PCA components instead of raw features, but the model becomes incredibly lightweight, fast, and robust against overfitting.

---

## 🎨 EXERCISE 7: Cluster Analysis (Unsupervised Grouping)
> **The Real Question:** *"I don't have target labels. How can I group my customers based on their behavior so my marketing team can target them differently?"*

### 1. K-Means & The Elbow Method
* **Inertia (WCSS):** Measures how far data points are from their cluster centers. We want this to be small.
* **The Elbow Plot:** As you add clusters, WCSS drops. But at some point, adding more clusters gives very little benefit. That "bend" in the elbow (often $K=5$ for customers) is the optimal number of groups.

### 2. The Customer Personas:
By looking at the mean values of each cluster, we translate numbers into business archetypes:
1. **Conservative Shoppers:** High Income, Low Spending. (Need high-value/luxury trust marketing).
2. **Target/VIP Shoppers:** High Income, High Spending. (Need premium loyalty programs).
3. **Impulsive Shoppers:** Low Income, High Spending. (Need flash sales and discount alerts).
4. **Frugal Shoppers:** Low Income, Low Spending. (Need basic budget options).
5. **Standard Shoppers:** Average Income, Average Spending. (Standard promotions).

---

## 🛒 EXERCISE 8: Association Analysis (Market Basket)
> **The Real Question:** *"Which items are bought together most frequently, and how can I use this to rearrange my store layout or build a recommendation engine?"*

### The Three Metrics of Association Rules:
1. **Support:** How frequently the item combination appears in the entire dataset. (e.g., Bread & Butter in 10% of all baskets).
2. **Confidence:** If a customer buys $A$, how likely are they to buy $B$? (e.g., If they buy Bread, there is an 80% chance they buy Butter).
3. **Lift:** How much *more* likely are they to buy $B$ given they bought $A$, compared to buying $B$ completely at random?
   * **Lift = 1:** No association (independent).
   * **Lift > 1:** Positive association (bought together more often than random chance).
   * **Lift < 1:** Negative association (if they buy $A$, they are *less* likely to buy $B$).

### The Actionable Recommendation:
If your top rule is `{SWEET CHILI SAUCE} -> {CHICKEN NUGGETS}` with a Lift of 3.5:
* **Digital:** Recommend Sweet Chili Sauce on the checkout page when Nuggets are added.
* **Physical:** Place the Sweet Chili Sauce bottles directly next to the freezer aisle containing Chicken Nuggets.
* **Pricing:** Bundle them together as a "Party Pack" discount.

---

## 🎯 Summary Checklist: When to Use What

| If your boss asks... | Use this analysis type... | Example tool... |
|----------------------|---------------------------|-----------------|
| *"What were our total sales last quarter?"* | **Descriptive** | Summary stats, bar charts |
| *"Why did our sales drop in Region X?"* | **Diagnostic** | Correlation heatmaps, boxplots |
| *"Is this sales increase just a random spike?"* | **Hypothesis Testing** | t-test, Chi-Square |
| *"What will our sales be next month?"* | **Predictive** | Linear/Logistic Regression |
| *"How should we allocate our ad budget to maximize sales?"* | **Prescriptive** | Sensitivity simulation, decision rules |
| *"How can I simplify this dataset of 50 columns?"* | **PCA** | Dimensionality reduction |
| *"Who are our customer segments?"* | **Cluster Analysis** | K-Means |
| *"What products are frequently bought together?"* | **Association Analysis** | Apriori, Association Rules |

---

*This guide was formatted to help you think like a Senior Data Analyst. Use it to write your reflection questions and understand the 'why' behind the Jupyter notebook outputs.*
