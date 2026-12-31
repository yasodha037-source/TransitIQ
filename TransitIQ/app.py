
from flask import Flask, render_template, request, jsonify
import pandas as pd
import requests
from pathlib import Path

app = Flask(__name__)

# Colab ML API
API_URL = "https://spinner-handcart-cytoplasm.ngrok-free.dev/predict"

# CSV folder
DATA_DIR = Path(__file__).resolve().parent / "data" / "processed" / "powerbi"


# Load CSV datasets
route_df = pd.read_csv(DATA_DIR / "route_performance.csv")
stop_df = pd.read_csv(DATA_DIR / "stop_performance.csv")
hour_df = pd.read_csv(DATA_DIR / "hourly_services.csv")
coverage_df = pd.read_csv(DATA_DIR / "route_coverage.csv")


# Home dashboard
@app.route("/")
def home():
    return render_template("index.html")


# Dashboard analytics API
@app.route("/api/dashboard")
def dashboard_data():

    # Top 10 routes by trip count
    top_routes = route_df.nlargest(10, "total_trips")

    # Top 10 busiest stops
    top_stops = stop_df.nlargest(10, "scheduled_visits")

    # Hourly scheduled services
    hourly = hour_df.sort_values("hour")

    # Top 10 routes by unique stop coverage
    top_coverage = coverage_df.nlargest(10, "unique_stops")

    return jsonify({
        "routes": {
            "labels": top_routes["route_short_name"].astype(str).tolist(),
            "values": top_routes["total_trips"].tolist()
        },

        "stops": {
            "labels": top_stops["stop_name"].astype(str).tolist(),
            "values": top_stops["scheduled_visits"].tolist()
        },

        "hours": {
            "labels": hourly["hour"].tolist(),
            "values": hourly["scheduled_visits"].tolist()
        },

        "coverage": {
            "labels": top_coverage["route_short_name"].astype(str).tolist(),
            "values": top_coverage["unique_stops"].tolist()
        }
    })


# ML prediction API
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True) or request.form

    route = data.get("route", "101")

    # These are demo values for the current API integration.
    model_data = {
        "route_short_name": route,
        "route_type": 3,
        "trip_headsign": "Sample Destination",
        "direction_id": 0,
        "stop_sequence": 5,
        "hour": 9,
        "stop_lat": 13.08,
        "stop_lon": 80.27
    }

    try:
        response = requests.post(
            API_URL,
            json=model_data,
            timeout=30
        )

        response.raise_for_status()
        result = response.json()

        return jsonify(result)

    except requests.RequestException as error:
        return jsonify({
            "error": "ML API connection failed: " + str(error)
        }), 502


if __name__ == "__main__":
    app.run(debug=True)
