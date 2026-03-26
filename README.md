#  Customer Segmentation & Spending Prediction

---

##  Executive Summary

This capstone project analyzes customer shopping behavior to uncover spending patterns, group customers into meaningful segments, and test whether purchase amount can be predicted from the available features.

The workflow combines:
- Exploratory Data Analysis (EDA)
- Customer Segmentation with KMeans
- Spending Prediction with regression models
- Deployment-ready outputs for a Streamlit app

The main conclusion is that **customer segmentation provides stronger business value than exact purchase prediction** with the current dataset.

---

## Business Problem

Retail businesses want to:
- identify high-value customers
- understand what drives spending
- improve promotions and loyalty strategies
- allocate marketing spend more effectively

This project answers:
- Are there natural customer segments in the data?
- Which factors are most associated with customer spending?
- Can we reliably predict purchase amount?

---
### Data Sources

**Dataset:**The dataset used in this project is sourced from Kaggle and can be accessed at https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset.
---
##  Project Workflow

`EDA → Feature Engineering → Segmentation → Modeling → Deployment`

---

##  Jupyter Notebooks

-  **EDA Notebook**  
  [1_Customer_Shopping_Behavior_data_analysis.ipynb](./1_Customer_Shopping_Behavior_data_analysis.ipynb)

-  **Customer Segmentation**  
  [2_Customer_Shopping_Behavior_customer_segmentation.ipynb](./2_Customer_Shopping_Behavior_customer_segmentation.ipynb)

-  **Spending Prediction Modeling**  
  [3_Customer_Shopping_Behavior_spending_prediction_modeling.ipynb](./3_Customer_Shopping_Behavior_spending_prediction_modeling.ipynb)

---

##  Key Visual Insights

###  Spending Distribution
![Spending Distribution](images/spending_distribution.png)

###  Average Spending by Category
![Category Spending](images/category_spending.png)

###  Top Regions by Revenue
![Regional Revenue](images/region_revenue.png)

###  Customer Segments (PCA)
![Cluster Visualization](images/pca_clusters.png)

---

##  Summary of Findings

###  Revenue Distribution
- Spending is unevenly distributed, with higher-value customers contributing a disproportionate share of revenue.
- Purchase amounts vary from lower routine purchases to premium transactions, making segmentation useful for business targeting.

###  Customer Characteristics
- Demographic factors such as age and gender show some variation in average spend, but they are not strong standalone predictors.
- Customer behavior appears to be influenced by multiple factors rather than any single variable.

###  Product Categories
- Product category is one of the clearest business drivers in the data.
- Some categories show higher average spending, making them strong candidates for targeted promotions and upselling.

###  Geography
- Revenue varies by location, with some regions contributing more total revenue than others.
- This supports regional targeting and more efficient allocation of marketing spend.

###  Promotions & Shipping
- Promotion usage exists across the customer base, but it does not appear to dramatically increase purchase amount.
- Shipping preferences are concentrated in a few methods, which may help operational planning and fulfillment optimization.

###  Segmentation Insights
- KMeans clustering identified broad customer groups with distinct spending behavior.
- The segmentation notebook translates those groups into practical personas such as:
  - Premium Customers
  - High Value Customers
  - Budget Customers

###  Modeling Insights
- Multiple regression models were compared using cross-validation and GridSearchCV.
- The best model can estimate purchase amount to some extent, but performance remains modest.
- This suggests the current feature set is better suited for **profiling and segmentation** than for highly accurate dollar prediction.

---

##  Model Overview

Regression models evaluated:
- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest Regressor

Modeling workflow:
- preprocessing with imputation, scaling, and one-hot encoding
- train/test split
- 5-fold cross-validation
- hyperparameter tuning with GridSearchCV
- final evaluation using RMSE, MAE, and R²

### Evaluation Metric
The primary metric is **RMSE (Root Mean Squared Error)** because it measures prediction error directly in dollars and penalizes larger misses more heavily.

---

##  Streamlit App

A deployment-ready Streamlit script is included:

-  [streamlit_purchase_app.py](./streamlit_purchase_app.py)

The app allows a user to:
- enter customer and purchase attributes
- generate a predicted purchase amount in real time
- reuse the saved trained model pipeline

---

##  Business Recommendations

- Focus on **high-value customer segments** rather than broad undifferentiated campaigns.
- Invest in **top-performing product categories** and regions.
- Rework promotions to increase **cart value**, not just conversion.
- Use segmentation to support retention, personalization, and campaign design.
- Collect richer data such as recency, channel, basket size, and customer tenure to improve future prediction performance.

---

##  Repository Structure

```text
capstone/
├── 1_Customer_Shopping_Behavior_data_analysis.ipynb
├── 2_Customer_Shopping_Behavior_customer_segmentation.ipynb
├── 3_Customer_Shopping_Behavior_spending_prediction_modeling.ipynb
├── streamlit_purchase_app.py
├── README.md
|── data/
    ├── shopping_behavior_updated 2.csv
└── images/
    ├── spending_distribution.png
    ├── category_spending.png
    ├── region_revenue.png
    └── pca_clusters.png
```
##  Output

```text
├── feature_columns.json
├── purchase_amount_model.pkl
├── model_results.json
├── streamlit_purchase_app.py

to run streamlit :
streamlit run streamlit_purchase_app.py

- webpage url pdf is given as : streamlit_purchase_app_screen.pdf
```
---

##  Final Takeaway

This project demonstrates an end-to-end analytics workflow with clear business relevance:

- strong exploratory data analysis
- customer segmentation with business personas
- honest predictive modeling evaluation
- deployment-ready artifacts for a simple interactive app

The most valuable outcome is not exact dollar prediction, but a practical framework for **customer understanding, targeting, and decision-making**.
