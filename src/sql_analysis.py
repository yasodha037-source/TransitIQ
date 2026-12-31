import sqlite3
import pandas as pd

db_path = "data/database/transitiq.db"

connection = sqlite3.connect(db_path)

print("=" * 55)
print("TRANSITIQ - SQL BUSINESS ANALYSIS")
print("=" * 55)

queries = {
    "1. TOP 10 ROUTES BY NUMBER OF TRIPS": """
        SELECT route_short_name,
               COUNT(DISTINCT trip_id) AS total_trips
        FROM bus_schedule
        GROUP BY route_short_name
        ORDER BY total_trips DESC
        LIMIT 10
    """,

    "2. TOP 10 BUSIEST STOPS": """
        SELECT stop_name,
               COUNT(*) AS scheduled_visits
        FROM bus_schedule
        GROUP BY stop_name
        ORDER BY scheduled_visits DESC
        LIMIT 10
    """,

    "3. HOURLY SCHEDULED BUS SERVICES": """
        SELECT
            CAST(substr(arrival_time, 1,
            instr(arrival_time, ':') - 1) AS INTEGER) % 24
            AS hour,
            COUNT(*) AS scheduled_visits
        FROM bus_schedule
        GROUP BY hour
        ORDER BY hour
    """,

    "4. TOP 10 ROUTES BY UNIQUE STOPS": """
        SELECT route_short_name,
               COUNT(DISTINCT stop_id) AS unique_stops
        FROM bus_schedule
        GROUP BY route_short_name
        ORDER BY unique_stops DESC
        LIMIT 10
    """
}

for title, query in queries.items():
    print("\n" + title)
    print("-" * 55)

    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))

connection.close()

print("\nSQL BUSINESS ANALYSIS COMPLETED!")
