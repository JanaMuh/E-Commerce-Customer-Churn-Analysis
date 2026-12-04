<div align="center">

<img src="assets/project-logo.jpg" alt="Project Logo" width="180">

# E-Commerce Customer Churn Analysis & Prediction

### From Customer Behavior to Data-Driven Retention

**Data Science Track | Tuwaiq Club | King Saud University**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Machine_Learning-Scikit_Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Deployment-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=flat-square)

[![Live Demo](https://img.shields.io/badge/Explore_Live_Demo-4338CA?style=for-the-badge&logo=streamlit&logoColor=white)](https://e-commerce-customer-churn-analysis.streamlit.app/)

---

## Project at a Glance

| Customers Analyzed | Churn Rate | Final Model | Validation F1-score |
|:---:|:---:|:---:|:---:|
| **5,630** | **16.84%** | **Random Forest** | **86.52%** |

*Model performance based on repeated group-aware cross-validation.*

</div>

## Team Members

<div align="center">

**Jana Almuhayzi — Team Leader**

Hoor Alonaiq · Mouath Alshayiqi · Abdulkareem Aldosari

Abdulaziz Alshuwaier · Alathoub Alosaimi

Aisha Ahmad · Mazen Alkhunaizan

</div>

---

## Project Overview

An end-to-end data science project that analyzes e-commerce customer behavior and predicts churn risk to support proactive, data-driven retention strategies.

The project is designed to support marketing teams, customer experience teams, and business decision-makers.

**Research Question**

> What customer behaviors are associated with churn in e-commerce, and how can we identify customers who are likely to leave?

## Dataset Information

| Attribute | Description |
|---|---|
| Dataset | E-Commerce Customer Churn Analysis and Prediction |
| Source | [Kaggle — Ankit Verma](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction) |
| Dataset Period | Approximately 2021 |
| Size | 5,630 customers × 20 original variables |
| Churned Customers | 948 (16.84%) |
| Retained Customers | 4,682 (83.16%) |
| Target Variable | Churn (0 = Retained, 1 = Churned) |

The dataset covers customer profiles, engagement, purchasing behavior, satisfaction, and complaints. The exact collection period is not documented.

[View Original Dataset and Data Dictionary](data/raw/E%20Commerce%20Dataset.xlsx)

---

## Key Findings

### 01 — Customer Tenure

Churned customers had a median tenure of **1 month**, compared with **10 months** for retained customers.

<div align="center">
<img src="figures/tenure_vs_churn.png" alt="Customer Tenure and Churn" width="600">
</div>

### 02 — Customer Complaints

Customers with complaints had a churn rate of **31.7%**, compared with **10.9%** among customers without complaints.

<div align="center">
<img src="figures/complaints_vs_churn.png" alt="Customer Complaints and Churn" width="600">
</div>

### 03 — Early Customer Risk

Customers with a tenure of 0–1 month had a churn rate of **51.5%**, compared with **7.3%** among customers with longer tenure.

> **Business Insight:** Early customer engagement and complaint resolution are promising areas for retention efforts. These findings represent observed associations rather than proven causal relationships.

---

## Project Workflow

```mermaid
flowchart TD
    A["Raw Dataset"] --> B["Data Cleaning"]
    B --> C["Exploratory Data Analysis"]
    C --> D["Feature Engineering"]
    D --> E["Modeling & Evaluation"]
    E --> F["Group-Aware Validation"]
    F --> G["Streamlit Deployment"]

    style A fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style B fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style C fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style D fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style E fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style F fill:#E8EAF6,stroke:#4338CA,color:#1E1B4B
    style G fill:#4338CA,stroke:#312E81,color:#FFFFFF
```

| Stage | Key Decisions and Outcomes |
|---|---|
| Data Cleaning | Applied median imputation to seven numerical columns, created missing-value indicators, standardized categories, and retained all customer records and potentially meaningful outliers. |
| EDA | Identified churn-related patterns in customer engagement, purchasing behavior, and experience. |
| Feature Engineering | Transformed 18 raw inputs into 36 model features and created an 80/20 stratified train-test split. |
| Modeling | Compared Dummy Classifier, Logistic Regression, and Random Forest. |
| Validation | Investigated overlapping customer profiles and applied group-aware cross-validation. |
| Deployment | Integrated the saved model and reusable preprocessing into Streamlit. |

---

## Model Performance

### Initial Model Comparison

Stratified 5-fold cross-validation on the training dataset:

| Model | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|
| Dummy Classifier (Baseline) | 0.00 | 0.00 | 0.00 | 0.50 |
| Logistic Regression | 0.74 | 0.60 | 0.66 | 0.91 |
| **Random Forest** | **0.92** | **0.75** | **0.83** | **0.97** |

Random Forest was selected for its superior performance. F1-score was prioritized because accuracy alone can be misleading when only 16.84% of customers belong to the churned class.

### Final Robustness Validation

<div align="center">

![Precision](https://img.shields.io/badge/Precision-92.70%25-4338CA?style=for-the-badge)
![Recall](https://img.shields.io/badge/Recall-81.24%25-4338CA?style=for-the-badge)
![F1 Score](https://img.shields.io/badge/F1_Score-86.52%25-4338CA?style=for-the-badge)
![ROC AUC](https://img.shields.io/badge/ROC_AUC-98.70%25-4338CA?style=for-the-badge)

*Repeated group-aware 5-fold cross-validation.*

</div>

Additional validation revealed that 17.2% of the initial test records shared predictor profiles with training records. Group-aware cross-validation was therefore used to obtain a more conservative performance estimate.

| Evaluation Approach | F1-score |
|---|---:|
| Initial Held-out Test | 92.56% |
| Test Without Overlapping Profiles | 90.53% |
| Repeated Standard Cross-Validation | 89.91% |
| **Repeated Group-Aware Cross-Validation** | **86.52%** |

### Limitations

- Validation uses the same dataset rather than independent external data.
- Feature timing relative to churn is not fully documented.
- Predicted churn probabilities are not calibrated.

Group-aware validation estimates the performance of the modeling approach rather than independently validating the deployed model. Further validation is required before production use.

---

## Interactive Application

The Streamlit application allows users to enter customer information, predict churn, view estimated churn probability, and explore selected analytical insights.

<div align="center">

**18 Raw Inputs → Preprocessing → 36 Features → Random Forest → Prediction**

[![Try the Application](https://img.shields.io/badge/Try_the_Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://e-commerce-customer-churn-analysis.streamlit.app/)

</div>

The application loads the saved model using `joblib` and applies the same preprocessing transformations used during model development without retraining.

## Run Locally

Python 3.12 is recommended.

```bash
git clone https://github.com/JanaMuh/E-Commerce-Customer-Churn-Analysis.git
cd E-Commerce-Customer-Churn-Analysis
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## Repository Guide

| File / Directory | Description |
|---|---|
| [assets/](assets/) | Project branding |
| [data/](data/) | Original and processed datasets |
| [figures/](figures/) | EDA visualizations |
| [models/](models/) | Trained and final saved models |
| [01_cleaning.ipynb](notebooks/01_cleaning.ipynb) | Data cleaning |
| [02_eda.ipynb](notebooks/02_eda.ipynb) | Exploratory data analysis |
| [03_features.ipynb](notebooks/03_features.ipynb) | Feature engineering |
| [04_modeling.ipynb](notebooks/04_modeling.ipynb) | Modeling and evaluation |
| [05_validation_preprocessing.ipynb](notebooks/05_validation_preprocessing.ipynb) | Robustness validation and preprocessing |
| [preprocessing/](preprocessing/) | Reusable preprocessing and input specifications |
| [app.py](app.py) | Streamlit application |
| [requirements.txt](requirements.txt) | Project dependencies |

## Technologies and Tools

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google_Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)

</div>

---

## Conclusion & Future Work

The project demonstrates how customer behavior analysis and machine learning can support proactive retention decisions.

| Business Recommendations | Future Improvements |
|---|---|
| Improve early customer onboarding | Validate on independent datasets |
| Prioritize complaint resolution | Calibrate churn probabilities |
| Target at-risk customers with retention offers | Optimize the classification threshold |
| Monitor customer engagement | Integrate with real-time business systems |

---

<div align="center">

### From Data to Insights. From Insights to Action.

Developed as part of the **Data Science Track at Tuwaiq Club, King Saud University**.

First Semester · 2026–2027

Special thanks to our mentors for their guidance and support.

Dataset credit: [Ankit Verma — Kaggle](https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction)

</div>
