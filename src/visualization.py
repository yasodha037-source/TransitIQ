
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/processed/TransitIQ_Master.csv.gz")

# Output folder
os.makedirs("outputs/charts", exist_ok=True)

sns.set_theme(style="whitegrid")

print("TRANSITIQ - VISUAL ANALYTICS")
print("-" * 40)

# 1. Top 10 Bus Routes
route_data = (
    df.groupby("route_short_name")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=route_data.index, y=route_data.values)
plt.title("Top 10 Bus Routes by Scheduled Stop Visits")
plt.xlabel("Bus Route")
plt.ylabel("Scheduled Stop Visits")
plt.tight_layout()
plt.savefig("outputs/charts/top_routes.png", dpi=300)
plt.close()

# 2. Top 10 Busiest Stops
stop_data = (
    df.groupby("stop_name")
    .size()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
sns.barplot(x=stop_data.values, y=stop_data.index)
plt.title("Top 10 Stops by Scheduled Bus Visits")
plt.xlabel("Scheduled Visits")
plt.ylabel("Bus Stop")
plt.tight_layout()
plt.savefig("outputs/charts/busiest_stops.png", dpi=300)
plt.close()

# 3. Hour-wise Bus Services
time_parts = df["arrival_time"].str.split(":")
df["hour"] = time_parts.str[0].astype(int) % 24

hour_data = df["hour"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
sns.lineplot(x=hour_data.index, y=hour_data.values, marker="o")
plt.title("Scheduled Bus Stop Visits by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Scheduled Stop Visits")
plt.xticks(range(24))
plt.tight_layout()
plt.savefig("outputs/charts/hourly_services.png", dpi=300)
plt.close()

# 4. Routes by Unique Stops
unique_stops = (
    df.groupby("route_short_name")["stop_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
sns.barplot(x=unique_stops.values, y=unique_stops.index)
plt.title("Top 10 Routes by Number of Unique Stops")
plt.xlabel("Unique Stops")
plt.ylabel("Bus Route")
plt.tight_layout()
plt.savefig("outputs/charts/unique_stops.png", dpi=300)
plt.close()

print("\nAll 4 charts generated successfully!")

print("\nSaved in: outputs/charts/")
