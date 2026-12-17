USE banking_risk;

SELECT COUNT(*) - COUNT(DISTINCT transaction_id) AS duplicate_rows
FROM transactions;

SELECT COUNT(*) - COUNT(monthly_income) AS missing_income
FROM customers;


###Create Clean TABLE
USE banking_risk;

-- Remove duplicate transactions
DROP TABLE IF EXISTS transactions_clean;
CREATE TABLE transactions_clean AS
SELECT DISTINCT * FROM transactions;

-- Fill missing income with the median
DROP TABLE IF EXISTS customers_clean;
CREATE TABLE customers_clean AS
WITH ranked AS (
    SELECT monthly_income,
           ROW_NUMBER() OVER (ORDER BY monthly_income) AS rn,
           COUNT(*) OVER () AS cnt
    FROM customers
    WHERE monthly_income IS NOT NULL
),
med AS (
    SELECT AVG(monthly_income) AS median_income
    FROM ranked
    WHERE rn IN (FLOOR((cnt + 1) / 2), CEIL((cnt + 1) / 2))
)
SELECT c.customer_id, c.age, c.city,
       COALESCE(c.monthly_income, m.median_income) AS monthly_income,
       c.monthly_income IS NULL AS income_was_missing,
       c.credit_score
FROM customers c
CROSS JOIN med m;

SELECT COUNT(*) AS clean_transactions FROM transactions_clean;
SELECT COUNT(*) AS clean_customers FROM customers_clean;
