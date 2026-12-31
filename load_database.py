
import sqlite3
import pandas as pd
import os

print("TRANSITIQ - SQL DATABASE LOADING")
print("-" * 40)

os.makedirs("data/database", exist_ok=True)

connection = sqlite3.connect(
    "data/database/transitiq.db"
)

df = pd.read_csv(
    "data/processed/TransitIQ_Master.csv.gz"
)

print("Dataset loaded:", len(df), "records")

df.to_sql(
    "bus_schedule",
    connection,
    if_exists="replace",
    index=False,
    chunksize=50000
)

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM bus_schedule")

count = cursor.fetchone()[0]

print("SQL records:", count)

connection.close()

print("\nDATABASE CREATED SUCCESSFULLY!")
