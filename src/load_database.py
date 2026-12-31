import sqlite3
import pandas as pd
import os

print("TRANSITIQ - DATABASE LOADING")
print("-" * 40)

os.makedirs("data/database", exist_ok=True)

df = pd.read_csv("data/processed/TransitIQ_Master.csv.gz")

print("Dataset loaded:", len(df))

connection = sqlite3.connect("data/database/transitiq.db")

df.to_sql(
    "bus_schedule",
    connection,
    if_exists="replace",
    index=False,
    chunksize=50000
)

count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM bus_schedule",
    connection
)

print("SQL records:", count.iloc[0, 0])

connection.close()

print("DATABASE CREATED SUCCESSFULLY!")
