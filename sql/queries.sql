

SELECT
scheme_name,
aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;



SELECT
substr(date,1,7) AS month,
AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY month;


SELECT
COUNT(*) AS sip_count
FROM fact_transactions
WHERE transaction_type='SIP';

SELECT
state,
COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


SELECT
scheme_name,
expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;



SELECT
scheme_name,
return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;



SELECT
category,
AVG(expense_ratio_pct)
FROM fact_performance
GROUP BY category;


SELECT
category,
AVG(sharpe_ratio)
FROM fact_performance
GROUP BY category;



SELECT
fund_house,
SUM(aum_crore) AS total_aum
FROM fact_performance
GROUP BY fund_house
ORDER BY total_aum DESC
LIMIT 10;



SELECT
risk_grade,
AVG(return_3yr_pct)
FROM fact_performance
GROUP BY risk_grade;
