USE banking_risk;

### Headline numbers
SELECT COUNT(*) AS total_loans,
       SUM(loan_amount) AS total_disbursed,
       ROUND(AVG(status = 'Defaulted') * 100, 2) AS default_rate_pct
FROM loans;

###Default rate by loan type
SELECT loan_type,
       COUNT(*) AS loans,
       ROUND(AVG(status = 'Defaulted') * 100, 2) AS default_rate_pct
FROM loans
GROUP BY loan_type
ORDER BY default_rate_pct DESC;

### Default rate by credit score
SELECT CASE WHEN c.credit_score < 620 THEN '1. Below 620'
            WHEN c.credit_score < 680 THEN '2. 620-679'
            WHEN c.credit_score < 750 THEN '3. 680-749'
            ELSE '4. 750+' END AS score_band,
       COUNT(*) AS loans,
       ROUND(AVG(l.status = 'Defaulted') * 100, 2) AS default_rate_pct
FROM loans l
JOIN customers_clean c ON c.customer_id = l.customer_id
GROUP BY score_band
ORDER BY score_band;

### Monthly transaction trend

SELECT DATE_FORMAT(txn_date, '%Y-%m') AS txn_month,
       txn_type,
       COUNT(*) AS txn_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions_clean
GROUP BY txn_month, txn_type
ORDER BY txn_month, txn_type;

### Customer risk segments
CREATE OR REPLACE VIEW customer_risk AS
SELECT c.customer_id, c.city, c.age, c.monthly_income, c.credit_score,
       l.loan_type, l.loan_amount, l.status,
       CASE WHEN c.credit_score < 620
              OR l.loan_amount > 36 * c.monthly_income THEN 'High'
            WHEN c.credit_score < 680 THEN 'Medium'
            ELSE 'Low' END AS risk_segment
FROM loans l
JOIN customers_clean c ON c.customer_id = l.customer_id;

SELECT risk_segment,
       COUNT(*) AS borrowers,
       ROUND(AVG(status = 'Defaulted') * 100, 2) AS default_rate_pct
FROM customer_risk
GROUP BY risk_segment;