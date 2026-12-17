from getpass import getpass
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

root = Path(__file__).resolve().parents[1]
images = root / "Images--BRA"

url = URL.create("mysql+pymysql", username="root",
                 password=getpass("MySQL root password: "),
                 host="localhost", database="banking_risk")
engine = create_engine(url)

risk = pd.read_sql("SELECT * FROM customer_risk", engine)
txns = pd.read_sql("SELECT * FROM transactions_clean", engine, parse_dates=["txn_date"])

risk["defaulted"] = (risk["status"] == "Defaulted").astype(int)
risk["loan_to_income"] = risk["loan_amount"] / (risk["monthly_income"] * 12)

print(risk.groupby("risk_segment")["defaulted"].agg(["count", "mean"]).round(3))
print(risk.groupby("status")[["credit_score", "loan_to_income"]].mean().round(2))
print(txns.groupby("txn_type")["amount"].agg(["count", "sum", "mean"]).round(2))

def save_chart(series, title, ylabel, filename):
    series.plot(kind="bar", title=title, ylabel=ylabel, xlabel="", rot=0, figsize=(8, 5))
    plt.tight_layout()
    plt.savefig(images / filename, dpi=150)
    plt.close()

save_chart(risk.groupby("loan_type")["defaulted"].mean() * 100,
           "Default rate by loan type", "Default rate (%)", "default_by_loan_type.png")
save_chart(risk.groupby("risk_segment")["defaulted"].mean().reindex(["Low", "Medium", "High"]) * 100,
           "Default rate by risk segment", "Default rate (%)", "default_by_segment.png")
save_chart(txns.groupby("txn_type")["amount"].sum() / 1e6,
           "Transaction value by type", "Amount (millions)", "value_by_txn_type.png")

print("Charts saved")