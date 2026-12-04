<div align="center">

<img src="assets/project-logo.jpg" alt="Project Logo" width="180">

# E-Commerce Customer Churn Analysis & Prediction

### From Customer Behavior to Data-Driven Retention

**Data Science Track · Tuwaiq Club · King Saud University**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/Machine_Learning-Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://e-commerce-customer-churn-analysis.streamlit.app/)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

An end-to-end data science project that transforms customer data into meaningful insights and actionable churn predictions.

[**Explore Live Demo**](https://e-commerce-customer-churn-analysis.streamlit.app/) · [**Dataset**](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction) · [**Key Findings**](#key-findings) · [**Model Performance**](#model-performance)

---

</div>

## Project at a Glance

<div align="center">

| Customers Analyzed | Customer Churn Rate | Final Model | Validation F1-score |
|:---:|:---:|:---:|:---:|
| **5,630** | **16.84%** | **Random Forest** | **86.52%** |

</div>

## Table of Contents

- [Project Overview](#project-overview)
- [Research Question](#research-question)
- [Dataset Information](#dataset-information)
- [Key Findings](#key-findings)
- [Project Workflow](#project-workflow)
- [Model Performance](#model-performance)
- [Validation and Limitations](#validation-and-limitations)
- [Interactive Application](#interactive-application)
- [Getting Started](#getting-started)
- [Repository Structure](#repository-structure)
- [Project Notebooks](#project-notebooks)
- [Technologies and Tools](#technologies-and-tools)
- [Business Recommendations](#business-recommendations)
- [Future Work](#future-work)
- [Team Members](#team-members)

---

## Project Overview

Customer retention is a key challenge in e-commerce. Understanding which customers are likely to leave and identifying the behavioral patterns associated with churn can help businesses make more informed retention decisions.

This project combines exploratory data analysis, feature engineering, machine learning, and an interactive prediction interface to support proactive customer retention strategies.

**Who benefits from this project?**

- Marketing teams planning targeted retention campaigns.
- Customer experience teams identifying areas for improvement.
- Business decision-makers seeking data-driven customer insights.

## Research Question

> What factors and behavioral patterns are associated with customer churn in e-commerce, and how can we predict which customers are likely to leave?

---

## Dataset Information

The project uses the **E-Commerce Customer Churn Analysis and Prediction** dataset provided by Ankit Verma on Kaggle.

| Attribute | Description |
|---|---|
| Data Source | [Kaggle – Ankit Verma](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction) |
| Dataset Period | Approximately 2021 |
| Total Customers | 5,630 |
| Original Variables | 20 |
| Churned Customers | 948 (16.84%) |
| Retained Customers | 4,682 (83.16%) |
| File Format | Excel (.xlsx) |
| Target Variable | Churn |

The dataset is associated with approximately 2021; the exact data collection period is not documented.

### Target Variable

| Value | Meaning |
|:---:|---|
| `0` | Customer retained |
| `1` | Customer churned |

### Dataset Characteristics

The dataset contains information about:

- **Customer Profile:** Demographics, city tier, and marital status.
- **Customer Engagement:** Tenure, time spent on the application, and registered devices.
- **Purchasing Behavior:** Order frequency, payment preferences, coupon usage, and cashback.
- **Customer Experience:** Satisfaction scores and complaint history.

The original Excel workbook contains two sheets: `E Comm`, which includes customer records, and `Data Dict`, which provides feature descriptions.

[View Original Dataset and Data Dictionary](data/raw/E%20Commerce%20Dataset.xlsx)

---

## Key Findings

### 01 — Customer Tenure

<div align="center">

| Churned Customers | Retained Customers |
|:---:|:---:|
| **1 month** | **10 months** |
| Median tenure | Median tenure |

<img src="figures/tenure_vs_churn.png" alt="Customer Tenure by Churn Status" width="700">

</div>

Customers who churned generally had shorter relationships with the platform, suggesting that early customer engagement is an important area for retention efforts.

### 02 — Customer Complaints

<div align="center">

| Customers With Complaints | Customers Without Complaints |
|:---:|:---:|
| **31.7%** | **10.9%** |
| Churn rate | Churn rate |

<img src="figures/complaints_vs_churn.png" alt="Customer Complaints and Churn Rate" width="700">

</div>

Customers who submitted complaints experienced nearly three times the churn rate of customers without complaints, highlighting the importance of customer experience and complaint resolution.

### 03 — Early Customer Risk

<div align="center">

| New Customers (0–1 Month) | Customers With Longer Tenure |
|:---:|:---:|
| **51.5%** | **7.3%** |
| Churn rate | Churn rate |

</div>

New customers exhibited substantially higher churn rates, suggesting that the early stages of the customer journey deserve particular attention.

> **Business Takeaway:** Early customer onboarding and effective complaint resolution are promising areas for proactive retention strategies. These findings represent observed associations, not proven causal relationships.

---

## Project Workflow

```mermaid
flowchart TD
    A["Raw Dataset"] --> B["Data Cleaning"]
    B --> C["Exploratory Data Analysis"]
    C --> D["Feature Engineering"]
    D --> E["Model Training & Evaluation"]
    E --> F["Group-Aware Validation"]
    F --> G["Model Selection & Preprocessing"]
    G --> H["Streamlit Application"]

    style A fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style B fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style C fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style D fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style E fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style F fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style G fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style H fill:#4338CA,stroke:#312E81,color:#FFFFFF
```

### Phase 01 — Data Cleaning

- Assessed missing values, duplicates, inconsistent categories, and potential outliers.
- Applied median imputation to seven numerical columns during initial cleaning.
- Created missing-value indicators to preserve information about missing observations.
- Standardized inconsistent categorical values.
- Retained all customer records and potentially meaningful outliers.

| Dataset | Rows | Columns |
|---|---:|---:|
| Original Dataset | 5,630 | 20 |
| Cleaned Dataset | 5,630 | 27 |

### Phase 02 — Exploratory Data Analysis

Explored customer demographics, engagement, purchasing behavior, satisfaction, and complaint history through descriptive statistics and visualizations.

The analysis identified customer tenure, complaint status, and early customer behavior as important churn-related patterns.

### Phase 03 — Feature Engineering

- Applied categorical encoding and numerical preprocessing.
- Created behavioral features related to new customers, complaints, and order activity.
- Excluded customer identifiers from predictive modeling.
- Prepared 36 numerical model features from 18 raw customer inputs.
- Created an 80/20 stratified training and testing split.

| Training Set | Testing Set | Model Features |
|:---:|:---:|:---:|
| **4,504** | **1,126** | **36** |

### Phase 04 — Modeling and Evaluation

Three classification approaches were evaluated:

- Dummy Classifier — majority-class baseline.
- Logistic Regression — interpretable classification model.
- Random Forest — ensemble-based classification model.

### Phase 05 — Validation and Preprocessing

Investigated identical customer feature profiles, performed group-aware cross-validation, and developed reusable preprocessing functions to ensure consistent model inputs.

### Phase 06 — Interface and Deployment

Integrated the saved Random Forest model with a Streamlit application, enabling interactive churn prediction and access to selected analytical insights.

---

## Model Performance

### Initial Model Comparison

The initial models were compared using stratified 5-fold cross-validation on the training dataset.

| Model | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|
| Dummy Classifier | 0.0000 | 0.0000 | 0.0000 | 0.5000 |
| Logistic Regression | 0.7443 | 0.5963 | 0.6614 | 0.9077 |
| **Random Forest** | **0.9168** | **0.7546** | **0.8272** | **0.9740** |

### Robustness Validation

Repeated group-aware 5-fold cross-validation was subsequently conducted across five repetitions, keeping identical customer predictor profiles within the same fold.

| Model | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|
| Dummy Classifier | 0.0000 | 0.0000 | 0.0000 | 0.5000 |
| Logistic Regression | 0.7504 | 0.5853 | 0.6569 | 0.9093 |
| **Random Forest** | **0.9270** | **0.8124** | **0.8652** | **0.9870** |

### Final Model — Random Forest

<div align="center">

![Precision](https://img.shields.io/badge/Precision-92.70%25-4338CA?style=for-the-badge)
![Recall](https://img.shields.io/badge/Recall-81.24%25-4338CA?style=for-the-badge)
![F1 Score](https://img.shields.io/badge/F1_Score-86.52%25-4338CA?style=for-the-badge)
![ROC AUC](https://img.shields.io/badge/ROC_AUC-98.70%25-4338CA?style=for-the-badge)

*Mean performance under repeated group-aware cross-validation.*

</div>

Random Forest was selected because it consistently outperformed the baseline and Logistic Regression across the evaluated classification metrics.

### Why F1-score?

The dataset is imbalanced, with only 16.84% of customers belonging to the churned class.

A majority-class classifier could achieve approximately 83% accuracy while failing to identify any churned customers.

Therefore, the project prioritizes:

| Metric | Purpose |
|---|---|
| Precision | Measures how many predicted churners actually churned. |
| Recall | Measures how many actual churners were successfully identified. |
| F1-score | Balances precision and recall. |
| ROC-AUC | Measures the model's ability to distinguish between classes across thresholds. |

Under group-aware validation, Random Forest identified approximately **81 out of every 100 churned customers**, with approximately **93% precision**.

---

## Validation and Limitations

### Investigating Model Reliability

During additional validation, the team identified identical predictor profiles shared by customers with different identifiers.

| Validation Finding | Result |
|---|---:|
| Customers sharing predictor profiles | 1,114 |
| Shared predictor-profile groups | 557 |
| Initial test records matching training profiles | 194 of 1,126 |
| Initial test overlap | 17.2% |

To reduce the risk of overly optimistic evaluation, the team performed repeated group-aware cross-validation with preprocessing rebuilt within each training fold.

### Random Forest Evaluation Summary

| Evaluation Approach | F1-score | ROC-AUC |
|---|---:|---:|
| Initial Held-out Test | 0.9256 | 0.9985 |
| Test Without Overlapping Profiles | 0.9053 | 0.9978 |
| Repeated Standard Cross-Validation | 0.8991 | 0.9904 |
| **Repeated Group-Aware Cross-Validation** | **0.8652** | **0.9870** |

These evaluation approaches use different validation designs. The group-aware results provide a more conservative estimate of the modeling approach's performance.

### Current Limitations

- Validation was conducted on the same Kaggle dataset rather than independent external data.
- Identical predictor profiles may affect conventional evaluation results.
- The timing of certain features relative to churn is not documented.
- Predicted churn probabilities have not been calibrated.
- The deployed model uses a classification threshold of 0.50.
- Performance on recent, real-world customer data remains unverified.

> **Responsible Use:** The application is an educational decision-support prototype. Group-aware validation estimates the performance of the modeling approach and does not independently validate the deployed model. Further external validation is required before production use.

---

## Interactive Application

<div align="center">

### Turn Customer Data into Churn Predictions

[![Launch Application](https://img.shields.io/badge/Launch_Live_Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://e-commerce-customer-churn-analysis.streamlit.app/)

</div>

The Streamlit application provides an interactive interface for exploring customer churn predictions without requiring programming knowledge.

### Application Features

| Feature | Description |
|---|---|
| Customer Input | Enter 18 customer-related variables. |
| Input Validation | Validate required fields, categories, and numerical ranges. |
| Automated Preprocessing | Transform raw inputs into 36 model features. |
| Churn Prediction | Predict whether a customer is likely to churn. |
| Estimated Probability | Display the model's estimated churn probability. |
| Analytical Insights | Explore selected customer churn visualizations. |

### How It Works

```mermaid
flowchart LR
    A["18 Raw Inputs"] --> B["Validation"]
    B --> C["Preprocessing"]
    C --> D["36 Model Features"]
    D --> E["Random Forest"]
    E --> F["Churn Prediction"]

    style A fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style B fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style C fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style D fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style E fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style F fill:#4338CA,stroke:#312E81,color:#FFFFFF
```

The application loads the saved model using `joblib` and applies the reusable preprocessing pipeline without retraining the model.

[View Input Specifications](preprocessing/input_spec.csv) · [View Preprocessing Code](preprocessing/preprocessing.py)

---

## Getting Started

### Option 1 — Online Application

Access the deployed application directly without installing any software:

**[E-Commerce Customer Churn Prediction App](https://e-commerce-customer-churn-analysis.streamlit.app/)**

### Option 2 — Run Locally

**Prerequisites:** Python 3.12 and Git.

#### 1. Clone the repository

```bash
git clone https://github.com/JanaMuh/E-Commerce-Customer-Churn-Analysis.git
cd E-Commerce-Customer-Churn-Analysis
```

#### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

#### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

#### 4. Launch the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## Repository Structure

```text
E-Commerce-Customer-Churn-Analysis/
│
├── assets/
│   └── project-logo.jpg
│
├── data/
│   ├── raw/
│   │   └── E Commerce Dataset.xlsx
│   └── processed/
│       ├── clean.csv
│       └── features.csv
│
├── figures/
│   ├── complaints_vs_churn.png
│   ├── satisfaction_vs_churn.png
│   └── tenure_vs_churn.png
│
├── models/
│   ├── final_model.joblib
│   ├── logistic_regression.joblib
│   └── random_forest.joblib
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_features.ipynb
│   ├── 04_modeling.ipynb
│   └── 05_validation_preprocessing.ipynb
│
├── preprocessing/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── preprocessing_artifacts.json
│   └── input_spec.csv
│
├── app.py
├── requirements.txt
└── README.md
```

## Project Notebooks

| Notebook | Description |
|---|---|
| [01 — Data Cleaning](notebooks/01_cleaning.ipynb) | Data quality assessment, missing values, and data cleaning. |
| [02 — Exploratory Data Analysis](notebooks/02_eda.ipynb) | Statistical analysis, visualizations, and customer insights. |
| [03 — Feature Engineering](notebooks/03_features.ipynb) | Feature transformation, encoding, and dataset preparation. |
| [04 — Modeling and Evaluation](notebooks/04_modeling.ipynb) | Model training, comparison, evaluation, and selection. |
| [05 — Validation and Preprocessing](notebooks/05_validation_preprocessing.ipynb) | Profile-overlap investigation, group-aware validation, and reusable preprocessing. |

The notebooks document the analytical workflow from the original dataset to the final predictive model.

---

## Technologies and Tools

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

</div>

| Category | Technologies |
|---|---|
| Data Processing | Python, Pandas, NumPy, OpenPyXL |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Interface and Deployment | Streamlit, Streamlit Community Cloud |
| Development Environment | Google Colab, Jupyter Notebooks |
| Version Control | GitHub |

All project dependencies are documented in [requirements.txt](requirements.txt).

---

## Business Recommendations

| Recommendation | Business Objective |
|---|---|
| Strengthen early customer onboarding | Improve engagement during the early stages of the customer journey. |
| Prioritize complaint resolution | Address customer dissatisfaction and potential churn risks. |
| Identify high-risk customers | Support targeted and proactive retention campaigns. |
| Monitor customer engagement | Identify behavioral changes that may indicate disengagement. |

The analytical findings and predictive model can support business decisions, while the effectiveness of specific retention interventions should be evaluated separately.

## Future Work

- Validate the modeling approach using independent and more recent datasets.
- Calibrate predicted churn probabilities.
- Optimize the classification threshold according to business objectives.
- Investigate feature timing and potential data leakage.
- Integrate the model with real-time customer management systems.
- Evaluate the effectiveness of targeted retention interventions.

---

## Team Members

<div align="center">

**Data Science Track — Tuwaiq Club, King Saud University**

| Team Member |
|---|
| Jana Almuhayzi — Team Leader |
| Hoor Alonaiq |
| Mouath Alshayiqi |
| Abdulkareem Aldosari |
| Abdulaziz Alshuwaier |
| Alathoub Alosaimi |
| Aisha Ahmad |
| Mazen Alkhunaizan |

</div>

## Acknowledgments

This project was developed as part of the Data Science Track at **Tuwaiq Club, King Saud University**, during the first semester of the 2026–2027 academic year.

Special thanks to the club and its mentors for their guidance and support throughout the project.

Dataset credit: [Ankit Verma — Kaggle](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction).

---

<div align="center">

### From Data to Insights. From Insights to Action.

**E-Commerce Customer Churn Analysis & Prediction**

Tuwaiq Club · King Saud University · 2026

[Back to Top](#e-commerce-customer-churn-analysis--prediction)

</div>
