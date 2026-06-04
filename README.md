# Mutual Fund Analytics Capstone Project

## Project Overview

This project analyses mutual fund performance, NAV trends, investor behaviour, risk metrics, and transaction patterns using SQLite, Python, Pandas, Seaborn, and Plotly.

---

## Dataset Summary

### 02_nav_history

Contains daily NAV records.

| Column    | Type   | Description            |
| --------- | ------ | ---------------------- |
| amfi_code | BIGINT | Mutual Fund Identifier |
| date      | TEXT   | NAV Date               |
| nav       | FLOAT  | Net Asset Value        |

---

### 07_scheme_performance_clean

Contains scheme performance metrics.

| Column            | Type   | Description             |
| ----------------- | ------ | ----------------------- |
| amfi_code         | BIGINT | Fund Identifier         |
| scheme_name       | TEXT   | Fund Name               |
| fund_house        | TEXT   | AMC Name                |
| category          | TEXT   | Fund Category           |
| return_1yr_pct    | FLOAT  | 1 Year Return           |
| return_3yr_pct    | FLOAT  | 3 Year Return           |
| return_5yr_pct    | FLOAT  | 5 Year Return           |
| alpha             | FLOAT  | Alpha                   |
| beta              | FLOAT  | Beta                    |
| sharpe_ratio      | FLOAT  | Sharpe Ratio            |
| aum_crore         | BIGINT | Assets Under Management |
| expense_ratio_pct | FLOAT  | Expense Ratio           |
| risk_grade        | TEXT   | Risk Classification     |

---

### 08_investor_transactions_clean

Contains investor transaction details.

| Column             | Type   | Description             |
| ------------------ | ------ | ----------------------- |
| investor_id        | TEXT   | Investor Identifier     |
| transaction_date   | TEXT   | Transaction Date        |
| amfi_code          | BIGINT | Fund Identifier         |
| transaction_type   | TEXT   | SIP/Lumpsum/Redemption  |
| amount_inr         | BIGINT | Investment Amount       |
| state              | TEXT   | Investor State          |
| city               | TEXT   | Investor City           |
| city_tier          | TEXT   | T30/B30 Classification  |
| age_group          | TEXT   | Investor Age Group      |
| gender             | TEXT   | Investor Gender         |
| annual_income_lakh | FLOAT  | Annual Income           |
| payment_mode       | TEXT   | Payment Method          |
| kyc_status         | TEXT   | KYC Verification Status |

---

## Tools Used

* Python
* SQLite
* Pandas
* NumPy
* Seaborn
* Matplotlib
* Plotly
* Jupyter Notebook
* VS Code

---

## Key EDA Findings

1. SBI Mutual Fund manages the highest cumulative AUM.
2. SIP transactions dominate investor activity.
3. Investors aged 26–35 represent a major investor segment.
4. T30 cities contribute more investment volume than B30 cities.
5. UPI is a widely used payment method.
6. Most investors have completed KYC verification.
7. Large-cap funds show lower volatility.
8. Small-cap funds offer higher return potential.
9. Similar-category funds exhibit stronger correlations.
10. Expense ratio alone is not a predictor of performance.

---

## Deliverables

* EDA_Analysis.ipynb
* SQLite Database
* PNG Charts
* Data Dictionary
* Git Repository

---

## Limitations

The provided dataset does not include:

* Historical AUM by year
* Folio growth history
* Portfolio sector allocation data

Therefore, those analyses could not be performed exactly as specified.
