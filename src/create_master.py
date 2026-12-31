
import os
import pandas as pd

folder = "data/mtc-bus"

print("TRANSITIQ - MASTER DATASET CREATION")
print("-" * 45)

# Load required GTFS files
stop_times = pd.read_csv(
    f"{folder}/stop_times.txt",
    dtype={"trip_id": "str", "stop_id": "str"}
)

trips = pd.read_csv(
    f"{folder}/trips.txt",
    dtype={"trip_id": "str", "route_id": "str"}
)

routes = pd.read_csv(
    f"{folder}/routes.txt",
    dtype={"route_id": "str"}
)

stops = pd.read_csv(
    f"{folder}/stops.txt",
    dtype={"stop_id": "str"}
)

print("All files loaded successfully!")

# Combine stop times with trip information
master = stop_times.merge(
    trips,
    on="trip_id",
    how="left"
)

print("Trips combined!")

# Add route information
master = master.merge(
    routes,
    on="route_id",
    how="left"
)

print("Routes combined!")

# Add stop information
master = master.merge(
    stops,
    on="stop_id",
    how="left"
)

print("Stops combined!")

# Select useful columns
columns = [
    "trip_id",
    "route_id",
    "route_short_name",
    "route_long_name",
    "service_id",
    "direction_id",
    "stop_id",
    "stop_name",
    "stop_sequence",
    "arrival_time",
    "departure_time",
    "stop_lat",
    "stop_lon",
    "vehicle_number",
    "service_tier"
]

master = master[columns]

# Save compressed master dataset
os.makedirs("data/processed", exist_ok=True)

output = "data/processed/TransitIQ_Master.csv.gz"

master.to_csv(
    output,
    index=False,
    compression="gzip"
)

print("\nMASTER DATASET CREATED!")
print("Total rows:", len(master))
print("Total columns:", len(master.columns))
print("Saved at:", output)

print("\nFirst 5 records:")
print(master.head().to_string(index=False))

print("\nMissing values:")
print(master.isnull().sum())
