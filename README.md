# Banking & Financial Risk Analytics

Loan default and transaction analysis using SQL, Python (Pandas) and Power BI.

**Note:** all data is synthetic, generated with `generate_data.py`. The default rules were built into the generator, so the results demonstrate the analysis method and are not real banking insights.

## Questions

- Which borrowers default more often?
- How does default rate differ by loan type and credit profile?
- What does transaction activity look like by type?

## Data

| Table | Rows | Contents |
|---|---|---|
| customers | 2,000 | age, city, monthly income, credit score |
| accounts | 3,000 | account type, open date, balance |
| transactions | 60,300 raw, 60,000 clean | date, type, amount |
| loans | 1,200 | loan type, amount, interest rate, status |

## Process

1. Generated the data in Python and loaded it into MySQL.
2. Removed 300 duplicate transactions and filled 40 missing incomes with the median.
3. Analysed default rates and transaction trends in SQL, and created a `customer_risk` view.
4. Checked the segments and built charts with Pandas and Matplotlib.
5. Built a two-page Power BI dashboard.

**Risk segments**

- **High:** credit score below 620, or loan above 3 years of income
- **Medium:** not High, and credit score 620 to 679
- **Low:** all others

## Findings

| Segment | Borrowers | Default rate |
|---|---|---|
| High | 364 | 23.6% |
| Medium | 284 | 15.5% |
| Low | 552 | 5.1% |

- Overall default rate is 13.2% (158 of 1,200 loans).
- High-risk borrowers are about 30% of loans but 54% of defaults.
- Defaulters had a lower average credit score (654) than active (695) and closed (701) borrowers.
- Their loans averaged 2.62 times annual income, against about 1.95 for the rest.
- UPI made up about 45% of transactions.

**Suggestion:** apply extra checks to applicants with a credit score below 620 or a loan above three years of income.

## Dashboard

![Risk Overview](Images--BRA/risk_overview.png)

![Transactions](Images--BRA/transactions.png)

## Folder structure

```
Data-BRA/      CSV files
SQL-BRA/       01_cleaning.sql, 02_analysis.sql
Python--BRA/   generate_data.py, load_data.py, analysis.py
PowerBI--BRA/  Risk_Control_Dashboard.pbix
Images--BRA/   charts and dashboard screenshots
```

## How to run

Requires Python, MySQL 8.4 and Power BI Desktop.

```
python -m venv .venv
.venv\Scripts\activate
pip install pandas numpy sqlalchemy pymysql cryptography matplotlib
python Python--BRA\generate_data.py
python Python--BRA\load_data.py
```

Run `01_cleaning.sql` and then `02_analysis.sql` in MySQL Workbench, followed by:

```
python Python--BRA\analysis.py
```

Open the `.pbix` file in Power BI Desktop to view the dashboard.

## Author

Shubham Jadhav
