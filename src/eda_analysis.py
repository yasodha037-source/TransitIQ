import pandas as pd

file_path = "data/processed/TransitIQ_Master.csv.gz"

df = pd.read_csv(file_path)

print("=" * 50)
print("TRANSITIQ - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

print("\n1. DATASET OVERVIEW")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\n2. TOP 10 BUS ROUTES BY SCHEDULED STOPS")
print(
    df.groupby("route_short_name")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\n3. TOP 10 BUSIEST STOPS BY SCHEDULED VISITS")
print(
    df.groupby("stop_name")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\n4. BUS SERVICES BY HOUR")
time_parts = df["arrival_time"].str.split(":")

df["hour"] = time_parts.str[0].astype(int) % 24

print(df["hour"].value_counts().sort_index())

print("\n5. ROUTES COVERING MOST UNIQUE STOPS")
print(
    df.groupby("route_short_name")["stop_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nEDA ANALYSIS COMPLETED!")