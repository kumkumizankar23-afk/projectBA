# STRIPE FRAUD INTELLIGENCE
### End-to-End Fraud Detection, Data Analytics & Risk Intelligence

<p align="center">
  **Turning Transaction Data into Actionable Fraud Insights**
</p>

---

## 1. Project Overview

Stripe Fraud Intelligence is an end-to-end data analytics and machine learning project designed to analyze financial transactions, identify fraudulent activities, and understand transaction-related risks.

The project combines Python, SQL, and machine learning techniques to explore transaction behavior, detect suspicious patterns, evaluate fraud detection models, and support data-driven risk monitoring.

Using the PaySim synthetic mobile money transaction dataset, this project demonstrates how data analytics and predictive modeling can contribute to fraud detection systems.

> **Dataset clarification:** The project uses PaySim synthetic mobile money data. It is an independent fraud analytics project and does not use actual Stripe customer or payment transactions.

## 2. Problem Statement

Financial fraud creates risks for customers and businesses. Identifying suspicious transactions among millions of legitimate transactions is challenging, particularly when fraudulent transactions represent a very small proportion of the data.

This project addresses the following questions:

- How can fraudulent transactions be identified?
- Which transaction types are associated with fraud?
- What patterns distinguish fraudulent transactions?
- Which machine learning model detects fraud more effectively?
- How can false fraud alerts be reduced?
- Which transaction features contribute most to fraud prediction?

## 3. Project Objectives

1. Inspect and understand large-scale transaction data.
2. Perform data quality checks and validation.
3. Analyze transaction patterns using exploratory data analysis.
4. Identify fraud trends and high-risk transaction categories.
5. Perform SQL-based fraud analysis using PostgreSQL.
6. Develop Logistic Regression and Random Forest models.
7. Compare model performance using classification metrics.
8. Analyze important fraud risk indicators.
9. Develop an interactive Power BI dashboard.
10. Present findings through a structured final report.

## 4. Dataset Information

**Dataset:** PaySim – Synthetic Financial Dataset for Mobile Money

**Source:** [Download from Kaggle](https://www.kaggle.com/datasets/ealaxi/paysim1)

| Dataset Information | Value |
|---|---:|
| Total Transactions | 6,362,620 |
| Total Features | 11 |
| Fraud Transactions | 8,213 |
| Non-Fraud Transactions | 6,354,407 |
| Missing Values | 0 |
| Duplicate Records | 0 |

### Important Features

| Feature | Description |
|---|---|
| step | Transaction time step |
| type | Transaction type |
| amount | Transaction amount |
| nameOrig | Sender identifier |
| oldbalanceOrg | Sender's previous balance |
| newbalanceOrig | Sender's new balance |
| nameDest | Receiver identifier |
| oldbalanceDest | Receiver's previous balance |
| newbalanceDest | Receiver's new balance |
| isFraud | Fraud transaction indicator |
| isFlaggedFraud | Existing fraud flag indicator |

**Target Variable:** `isFraud`

- `0` – Non-Fraud
- `1` – Fraud

## 5. Technologies & Tools

| Technology | Application |
|---|---|
| Python | Data analysis and model development |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| PostgreSQL | Database management and SQL analysis |
| Power BI | Interactive data visualization |
| VS Code | Python development |
| GitHub | Version control and project documentation |

## 6. Project Methodology

### Phase 1 – Data Inspection
- Loaded the PaySim dataset.
- Examined dataset dimensions and columns.
- Checked data types and fraud distribution.

### Phase 2 – Data Quality & Validation
- Checked missing values.
- Identified duplicate records.
- Checked negative transaction amounts.
- Validated transaction types and fraud labels.

### Phase 3 – Exploratory Data Analysis
- Fraud vs. non-fraud distribution.
- Fraud transactions by transaction type.
- Fraud percentage by transaction type.
- Transaction amount distribution.
- Fraud trends over time.
- Fraud vs. non-fraud transaction amount comparison.

### Phase 4 – SQL Analysis
Used PostgreSQL to perform:
- Total fraud and non-fraud transaction analysis.
- Fraud percentage calculation.
- Fraud amount analysis.
- Fraud distribution by transaction type.
- High-value fraud identification.
- Transaction balance analysis.
- Fraud trends across time steps.

### Phase 5 – Machine Learning
Developed two classification models:

**1. Logistic Regression**
- Prepared transaction features.
- Converted transaction types into numerical values.
- Split the dataset into training and testing sets.
- Applied class weighting.
- Evaluated fraud predictions.

**2. Random Forest**
- Prepared transaction features.
- Addressed class imbalance through training-data sampling.
- Trained a Random Forest classifier.
- Evaluated model predictions.
- Examined feature importance.
- Saved the trained model.

### Phase 6 – Model Evaluation
Compared both models using:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### Phase 7 – Fraud Risk Analysis
Analyzed:
- Total fraudulent transaction value.
- Average and maximum fraud amount.
- Fraud distribution by transaction type.
- High-value fraudulent transactions.
- Important features influencing model predictions.

### Phase 8 – Power BI Dashboard
Planned dashboard components:
- Transaction overview.
- Fraud and non-fraud distribution.
- Fraud amount analysis.
- Fraud by transaction type.
- Fraud trends.
- Key performance indicators.

## 7. Machine Learning Model Performance

The following results were obtained from the test dataset.

| Evaluation Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 96.13% | 98.91% |
| Precision | 3% | 11% |
| Recall | 92% | 99% |
| F1-score | 6% | 19% |

### Confusion Matrix

**Logistic Regression**

| | Predicted Non-Fraud | Predicted Fraud |
|---|---:|---:|
| Actual Non-Fraud | 1,221,707 | 49,174 |
| Actual Fraud | 128 | 1,515 |

**Random Forest**

| | Predicted Non-Fraud | Predicted Fraud |
|---|---:|---:|
| Actual Non-Fraud | 1,257,083 | 13,798 |
| Actual Fraud | 12 | 1,631 |

### Model Comparison Insights

- Random Forest achieved higher accuracy than Logistic Regression.
- Random Forest detected 1,631 fraudulent transactions out of 1,643 actual fraud cases in the test set.
- Random Forest produced fewer false positives than Logistic Regression.
- Its precision is still low, showing that further reduction of false alerts is necessary.

**Selected Model:** Random Forest, based on the current evaluation results.

## 8. Fraud Risk Analysis – Key Findings

| Risk Indicator | Result |
|---|---:|
| Total Fraud Transactions | 8,213 |
| Total Fraud Amount | 12,056,415,427.84 |
| Average Fraud Amount | 1,467,967.30 |
| Maximum Fraud Amount | 10,000,000 |
| CASH_OUT Fraud | 4,116 |
| TRANSFER Fraud | 4,097 |
| Fraud Above 1 Lakh | 6,506 |

*Amounts are reported in the dataset's units, not assumed to be INR or USD.*

### Important Observations

1. Fraud transactions occur in CASH_OUT and TRANSFER categories in this dataset.
2. CASH_OUT has slightly more fraud transactions than TRANSFER.
3. A substantial number of fraud transactions involve amounts above 1 lakh.
4. `oldbalanceOrg` was the most influential feature in the current Random Forest model.
5. Transaction balance information plays an important role in the model's predictions.

## 9. Feature Importance

The Random Forest model identified the following important features:

| Feature | Importance |
|---|---:|
| oldbalanceOrg | 0.3059 |
| newbalanceOrig | 0.1791 |
| amount | 0.1467 |
| type_TRANSFER | 0.0899 |
| type_PAYMENT | 0.0691 |
| step | 0.0594 |
| newbalanceDest | 0.0531 |
| type_CASH_OUT | 0.0491 |

The sender's previous balance (`oldbalanceOrg`) was the most influential feature in the current model.

## 10. Repository Structure

```text
projectBA/
│
├── dataset/
│   └── PaySim CSV file (download separately)
│
├── sql/
│   └── fraud_analysis.sql
│
├── 01_data_inspection.py
├── 02_data_cleaning.py
├── 03_data_validation.py
├── 04_eda.py
├── 05_model.py
├── 06_random_forest.py
├── 07_model_comparison.py
├── 08_risk_analysis.py
│
├── rf_model.pkl
├── requirements.txt
└── README.md
```

Additional deliverables, including the Power BI dashboard and final project report, will be added as they are completed.

## 11. Installation & Setup

### Step 1 – Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### Step 2 – Navigate to the Project Folder

```bash
cd projectBA
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 – Download the Dataset

Download the PaySim dataset from Kaggle and place the CSV file inside the `dataset` folder.

### Step 5 – Run the Python Scripts

Run the scripts from the main project directory.

```bash
python 01_data_inspection.py
python 02_data_cleaning.py
python 03_data_validation.py
python 04_eda.py
python 05_model.py
python 06_random_forest.py
python 07_model_comparison.py
python 08_risk_analysis.py
```

### Step 6 – SQL Analysis

Create the PostgreSQL database and table, import the dataset, and execute the queries available in:

`sql/fraud_analysis.sql`

## 12. Project Limitations

- PaySim is synthetic data and may not represent every real-world fraud pattern.
- Fraud transactions are highly imbalanced compared with legitimate transactions.
- The current Random Forest model still produces false fraud alerts.
- Model performance on synthetic data does not guarantee performance on real payment systems.
- Further testing and threshold optimization are required before any real-world application.

## 13. Future Enhancements

- Improve precision and reduce false positives.
- Optimize classification thresholds.
- Explore additional machine learning algorithms.
- Improve fraud risk scoring.
- Develop an interactive Power BI dashboard.
- Add detailed model evaluation visualizations.
- Prepare a comprehensive project report.

## 14. Conclusion

Stripe Fraud Intelligence demonstrates the practical use of data analytics, SQL, and machine learning for transaction fraud analysis.

The project combines data preparation, exploratory analysis, database querying, predictive modeling, and risk evaluation into a structured analytical workflow.

The current results show that Random Forest performs better than Logistic Regression on the selected evaluation metrics. However, improving precision and reducing false alerts remain important areas for further development.

---

## Project Information

**Project Name:** Stripe Fraud Intelligence  
**Domain:** Data Analytics & Financial Fraud Detection  
**Dataset:** PaySim Synthetic Financial Dataset  
**Development Tools:** Python, PostgreSQL, Power BI  
**Project Type:** Data Analytics Internship Project  
**Status:** In Progress

