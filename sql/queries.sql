-- Top 5 Funds by AUM

SELECT
fund_house,
aum_crore
FROM fact_aum
ORDER BY aum_crore DESC
LIMIT 5;

-- Average NAV

SELECT
amfi_code,
AVG(nav)
FROM fact_nav
GROUP BY amfi_code;

-- Transaction By State

SELECT
state,
COUNT(*)
FROM fact_transactions
GROUP BY state;

-- Low Expense Ratio

SELECT
scheme_name,
expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1;

-- Top Returns

SELECT
amfi_code,
return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;