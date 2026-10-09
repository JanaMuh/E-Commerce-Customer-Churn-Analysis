# E-Commerce Customer Churn Analysis & Prediction
<p align="center">
  <img src="assets/project-logo.jpg" alt="Project Logo" width="180">
</p>

## Project Overview

This project focuses on analyzing customer churn in e-commerce by examining customer behavior and purchasing patterns to understand why some customers continue shopping while others stop.

The project aims to identify patterns and factors associated with customer churn, generate actionable insights, and provide recommendations that may help businesses improve customer retention.

Additionally, the project plans to explore machine learning techniques to predict customers who may be at risk of churn, enabling businesses to take proactive retention measures.

## Problem Statement

**Main Research Question:**

What factors and behavioral patterns are associated with customer churn in e-commerce, and how can we predict the likelihood of customer churn?

**Project Description:**

We aim to analyze customer data to identify factors associated with churn and train a machine learning model to predict customers at risk of leaving, helping marketing teams and decision-makers take proactive measures to improve customer retention.

## Project Objectives

- Explore and understand customer behavior and purchasing patterns.
- Identify key factors and patterns associated with customer churn.
- Clean and preprocess the dataset for analysis.
- Perform exploratory data analysis (EDA) to investigate customer churn.
- Explore the development of machine learning models to predict customer churn.
- Evaluate predictive model performance using appropriate classification metrics.
- Generate actionable insights and recommendations to support customer retention strategies.

## Dataset Information

**Dataset Name:** E-Commerce Customer Churn Analysis and Prediction

**Source:** [Kaggle – Ankit Verma](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction)

**File Location:** `data/raw/E Commerce Dataset.xlsx`

| Attribute | Description |
|---|---|
| Total Records | 5,630 customers |
| Total Columns | 20 |
| File Format | Excel (.xlsx) |
| Target Variable | Churn |

The Excel workbook contains two sheets:

- **E Comm:** Customer records used for analysis and prediction.
- **Data Dict:** Descriptions of the dataset variables.

### Target Variable

`Churn` indicates whether a customer has left the platform.

- `0`: Customer retained
- `1`: Customer churned

## Data Dictionary

| Feature | Description |
|---|---|
| CustomerID | Unique customer identifier |
| Churn | Customer churn status (0 or 1) |
| Tenure | Customer tenure with the company |
| PreferredLoginDevice | Customer's preferred login device |
| CityTier | Customer's city tier |
| WarehouseToHome | Distance between warehouse and customer's home |
| PreferredPaymentMode | Preferred payment method |
| Gender | Customer's gender |
| HourSpendOnApp | Hours spent on the application or website |
| NumberOfDeviceRegistered | Number of registered devices |
| PreferedOrderCat | Preferred product category |
| SatisfactionScore | Customer satisfaction score |
| MaritalStatus | Customer's marital status |
| NumberOfAddress | Number of registered addresses |
| Complain | Whether the customer submitted a complaint |
| OrderAmountHikeFromlastYear | Percentage increase in order amount from last year |
| CouponUsed | Number of coupons used in the previous month |
| OrderCount | Number of orders placed in the previous month |
| DaySinceLastOrder | Days since the customer's last order |
| CashbackAmount | Average cashback amount in the previous month |

## Planned Methodology

The project is expected to follow these stages:

1. **Data Understanding:** Examine the dataset and understand its features.
2. **Data Cleaning:** Handle missing values, duplicates, and potential inconsistencies.
3. **Exploratory Data Analysis (EDA):** Investigate customer behavior and identify churn-related patterns.
4. **Feature Engineering:** Prepare and transform relevant variables for predictive modeling.
5. **Machine Learning:** Explore and compare classification models for customer churn prediction.
6. **Model Evaluation:** Evaluate model performance using appropriate metrics such as Precision, Recall, F1-score, and ROC-AUC.
7. **Business Insights:** Interpret findings and propose data-driven customer retention strategies.

## Project Structure

```text
E-Commerce-Customer-Churn-Analysis/
├── data/
│   └── raw/
│       └── E Commerce Dataset.xlsx
└── README.md
```

The project structure will be updated as additional analysis files, notebooks, and model outputs are added.

## Project Status

**In Progress**

The project is currently in the initial planning and documentation stage. Data analysis and machine learning development are planned for subsequent phases.

## Dataset Credit

Dataset provided by Ankit Verma on Kaggle:

https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction
