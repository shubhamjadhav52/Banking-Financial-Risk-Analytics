from getpass import getpass
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

data = Path(__file__).resolve().parents[1] / "Data-BRA"
password = getpass("MySQL root password: ")

def connect(db=None):
    url = URL.create("mysql+pymysql", username="root", password=password,
                     host="localhost", port=3306, database=db)
    return create_engine(url)

# Create the database if it doesn't exist
with connect().begin() as conn:
    conn.execute(text("CREATE DATABASE IF NOT EXISTS banking_risk"))

engine = connect("banking_risk")
dates = {"accounts": ["open_date"], "transactions": ["txn_date"], "loans": ["disbursal_date"]}

for name in ["customers", "accounts", "transactions", "loans"]:
    df = pd.read_csv(data / f"{name}.csv", parse_dates=dates.get(name, []))
    df.to_sql(name, engine, if_exists="replace", index=False, chunksize=5000)
    print(name, "loaded:", len(df))