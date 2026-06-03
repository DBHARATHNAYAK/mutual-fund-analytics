# Mutual Fund Analytics - Data Dictionary

## Dataset: 02_nav_history.csv

| Column Name | Data Type | Business Definition                                | Source             |
| ----------- | --------- | -------------------------------------------------- | ------------------ |
| amfi_code   | INTEGER   | Unique identifier assigned to a mutual fund scheme | 02_nav_history.csv |
| date        | DATE      | Date on which NAV was recorded                     | 02_nav_history.csv |
| nav         | FLOAT     | Net Asset Value of the scheme on that date         | 02_nav_history.csv |

---

## Dataset: 08_investor_transactions_clean.csv

| Column Name        | Data Type | Business Definition                 | Source                       |
| ------------------ | --------- | ----------------------------------- | ---------------------------- |
| investor_id        | INTEGER   | Unique investor identifier          | 08_investor_transactions.csv |
| transaction_date   | DATE      | Date of transaction                 | 08_investor_transactions.csv |
| amfi_code          | INTEGER   | Mutual fund scheme identifier       | 08_investor_transactions.csv |
| transaction_type   | TEXT      | SIP, Lumpsum, or Redemption         | 08_investor_transactions.csv |
| amount_inr         | FLOAT     | Transaction amount in Indian Rupees | 08_investor_transactions.csv |
| state              | TEXT      | Investor state                      | 08_investor_transactions.csv |
| city               | TEXT      | Investor city                       | 08_investor_transactions.csv |
| city_tier          | TEXT      | Tier classification of city         | 08_investor_transactions.csv |
| age_group          | TEXT      | Investor age category               | 08_investor_transactions.csv |
| gender             | TEXT      | Investor gender                     | 08_investor_transactions.csv |
| annual_income_lakh | FLOAT     | Annual income in lakhs              | 08_investor_transactions.csv |
| payment_mode       | TEXT      | Mode of payment used                | 08_investor_transactions.csv |
| kyc_status         | TEXT      | KYC verification status             | 08_investor_transactions.csv |

---

## Dataset: 07_scheme_performance_clean.csv

| Column Name        | Data Type | Business Definition                  | Source                    |
| ------------------ | --------- | ------------------------------------ | ------------------------- |
| amfi_code          | INTEGER   | Unique mutual fund identifier        | 07_scheme_performance.csv |
| scheme_name        | TEXT      | Name of mutual fund scheme           | 07_scheme_performance.csv |
| fund_house         | TEXT      | Asset Management Company (AMC)       | 07_scheme_performance.csv |
| category           | TEXT      | Scheme category                      | 07_scheme_performance.csv |
| plan               | TEXT      | Plan type (Regular/Direct)           | 07_scheme_performance.csv |
| return_1yr_pct     | FLOAT     | One-year return percentage           | 07_scheme_performance.csv |
| return_3yr_pct     | FLOAT     | Three-year return percentage         | 07_scheme_performance.csv |
| return_5yr_pct     | FLOAT     | Five-year return percentage          | 07_scheme_performance.csv |
| benchmark_3yr_pct  | FLOAT     | Benchmark return percentage          | 07_scheme_performance.csv |
| alpha              | FLOAT     | Excess return over benchmark         | 07_scheme_performance.csv |
| beta               | FLOAT     | Market risk measure                  | 07_scheme_performance.csv |
| sharpe_ratio       | FLOAT     | Risk-adjusted performance metric     | 07_scheme_performance.csv |
| sortino_ratio      | FLOAT     | Downside risk-adjusted return metric | 07_scheme_performance.csv |
| std_dev_ann_pct    | FLOAT     | Annualized volatility percentage     | 07_scheme_performance.csv |
| max_drawdown_pct   | FLOAT     | Maximum observed loss from peak      | 07_scheme_performance.csv |
| aum_crore          | FLOAT     | Assets Under Management (₹ Crore)    | 07_scheme_performance.csv |
| expense_ratio_pct  | FLOAT     | Fund management fee percentage       | 07_scheme_performance.csv |
| morningstar_rating | INTEGER   | Morningstar rating score             | 07_scheme_performance.csv |
| risk_grade         | TEXT      | Risk classification of scheme        | 07_scheme_performance.csv |
