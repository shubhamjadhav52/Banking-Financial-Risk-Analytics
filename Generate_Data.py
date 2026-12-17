from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)          # same data on every run
out = Path(__file__).resolve().parents[1] / "Data-BRA"

# Customers
n = 2000
customers = pd.DataFrame({
    "customer_id": np.arange(1, n + 1),
    "age": rng.integers(21, 66, n),
    "city": rng.choice(["Mumbai", "Pune", "Delhi", "Bengaluru", "Ahmedabad"], n),
    "monthly_income": rng.lognormal(np.log(45000), 0.5, n).round(-2),
    "credit_score": rng.normal(690, 70, n).clip(350, 880).astype(int),
})

# Accounts: at least one per customer
ids = np.concatenate([customers.customer_id, rng.choice(customers.customer_id, 1000)])
m = len(ids)
accounts = pd.DataFrame({
    "account_id": np.arange(1, m + 1),
    "customer_id": ids,
    "account_type": rng.choice(["Savings", "Current", "Salary"], m, p=[0.6, 0.15, 0.25]),
    "open_date": pd.Timestamp("2019-01-01") + pd.to_timedelta(rng.integers(0, 2100, m), unit="D"),
    "balance": rng.lognormal(np.log(40000), 0.9, m).round(2),
})

# Transactions
t = 60000
transactions = pd.DataFrame({
    "transaction_id": np.arange(1, t + 1),
    "account_id": rng.choice(accounts.account_id, t),
    "txn_date": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 699, t), unit="D"),
    "txn_type": rng.choice(["UPI", "Deposit", "Withdrawal", "Transfer", "Bill Payment"], t,
                           p=[0.45, 0.15, 0.15, 0.15, 0.10]),
    "amount": rng.lognormal(np.log(2500), 1.0, t).round(2),
})

# Loans: default risk depends on credit score, loan size and loan type
k = 1200
b = customers.sample(k, random_state=7).reset_index(drop=True)
loan_type = rng.choice(["Home", "Personal", "Car", "Education"], k, p=[0.2, 0.4, 0.25, 0.15])
base = pd.Series(loan_type).map({"Home": 2500000, "Personal": 300000,
                                 "Car": 700000, "Education": 800000})
amount = (base * rng.lognormal(0, 0.35, k)).round(-3)
score = b.credit_score
risk = (0.04 + 0.25 * (score < 620) + 0.08 * score.between(620, 679)
        + 0.08 * (amount / (b.monthly_income * 12) > 3) + 0.06 * (loan_type == "Personal"))
status = np.where(rng.random(k) < risk, "Defaulted",
                  rng.choice(["Active", "Closed"], k, p=[0.75, 0.25]))
loans = pd.DataFrame({
    "loan_id": np.arange(1, k + 1),
    "customer_id": b.customer_id,
    "loan_type": loan_type,
    "loan_amount": amount,
    "interest_rate": (10.5 + (750 - score) / 50).clip(8.5, 18).round(2),
    "disbursal_date": pd.Timestamp("2023-01-01") + pd.to_timedelta(rng.integers(0, 1095, k), unit="D"),
    "status": status,
})

# Add some messy data to clean later
customers.loc[rng.choice(n, 40, replace=False), "monthly_income"] = np.nan
transactions = pd.concat([transactions, transactions.sample(300, random_state=1)])

for name, df in [("customers", customers), ("accounts", accounts),
                 ("transactions", transactions), ("loans", loans)]:
    df.to_csv(out / f"{name}.csv", index=False)
    print(name, len(df))