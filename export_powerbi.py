
import os
import sqlite3
import pandas as pd

print("TRANSITIQ - POWER BI DATA EXPORT")
print("-" * 45)

os.makedirs("data/processed/powerbi", exist_ok=True)

connection = sqlite3.connect("data/database/transitiq.db")

exports = {
    "route_performance.csv": """
        SELECT
            route_id,
            route_short_name,
            route_long_name,
            COUNT(DISTINCT trip_id) AS total_trips,
            COUNT(*) AS scheduled_stop_visits,
            COUNT(DISTINCT stop_id) AS unique_stops
        FROM bus_schedule
        GROUP BY route_id, route_short_name, route_long_name
        ORDER BY total_trips DESC
    """,

    "stop_performance.csv": """
        SELECT
            stop_id,
            stop_name,
            COUNT(*) AS scheduled_visits,
            COUNT(DISTINCT trip_id) AS unique_trips
        FROM bus_schedule
        GROUP BY stop_id, stop_name
        ORDER BY scheduled_visits DESC
    """,

    "hourly_services.csv": """
        SELECT
            CAST(
                substr(arrival_time, 1,
                instr(arrival_time, ':') - 1)
                AS INTEGER
            ) % 24 AS hour,
            COUNT(*) AS scheduled_visits,
            COUNT(DISTINCT trip_id) AS unique_trips
        FROM bus_schedule
        GROUP BY hour
        ORDER BY hour
    """,

    "route_coverage.csv": """
        SELECT
            route_short_name,
            COUNT(DISTINCT stop_id) AS unique_stops
        FROM bus_schedule
        GROUP BY route_short_name
        ORDER BY unique_stops DESC
    """
}

for filename, query in exports.items():

    df = pd.read_sql_query(query, connection)

    output_path = os.path.join(
        "data/processed/powerbi",
        filename
    )

    df.to_csv(output_path, index=False)

    print(filename, "| Rows:", len(df))

connection.close()

print("\nALL POWER BI DATASETS EXPORTED!")
