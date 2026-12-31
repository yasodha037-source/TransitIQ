# 🚌 TransitIQ – Public Transport Intelligence System

## 📌 Project Overview

TransitIQ is a data-driven public transport intelligence system developed to analyse Chennai MTC bus schedules, route performance, stop activity, and service distribution. It combines data analytics, interactive dashboards, and machine learning to provide meaningful insights into public transportation operations.

## 🎯 Objectives

- Analyse bus route performance and scheduled trips.
- Identify the busiest bus stops based on scheduled stop visits.
- Understand hourly bus service distribution.
- Visualise transport data through interactive dashboards.
- Classify bus service categories using Machine Learning.

## 🚀 Key Features

### 1. Dashboard Overview
Displays important transport statistics, including total routes, trips, stops, and scheduled stop visits.

### 2. Route Analysis
Analyses bus routes based on scheduled trips and unique stop coverage.

### 3. Stop Analysis
Identifies frequently served bus stops and analyses hourly service patterns.

### 4. AI-Based Service Tier Prediction
Uses a Random Forest Classification model to classify bus services into:
- AC
- Executive
- Express
- Ordinary

## 🛠️ Tools & Technologies

Python, Flask, HTML, CSS, JavaScript, Pandas, NumPy, Power BI, Chart.js, Random Forest, Scikit-learn, SQLite, VS Code, Google Colab.

## 📂 Project Structure

```text
TransitIQ/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│
├── data/
│   ├── mtc-bus/
│   ├── processed/
│   └── database/
│
├── src/
│
├── outputs/
│   ├── charts/
│   └── models/
│
└── README.md
```

## 📊 Dataset

The project uses Chennai Metropolitan Transport Corporation (MTC) GTFS static schedule data.

Dataset includes:
- Bus routes
- Bus stops
- Trip schedules
- Arrival and departure times
- Stop sequences
- Route and stop information

## 🤖 Machine Learning

A Random Forest Classifier is used to classify bus service tiers based on timetable-related features. The model is trained using Google Colab and integrated with the Flask application through an API.

## ⚙️ Installation & Execution

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the project folder**

```bash
cd TransitIQ
```

**Step 3: Install dependencies**

```bash
pip install flask pandas numpy requests
```

**Step 4: Run the application**

```bash
python app.py
```

**Step 5: Open in browser**

```text
http://127.0.0.1:5000
```

## 🔍 Expected Outcomes

- Better understanding of scheduled public transport operations.
- Identification of highly served routes and stops.
- Visual analysis of hourly service patterns.
- Machine learning-based bus service classification.

## ⚠️ Limitations

- The project uses static GTFS schedule data, not live GPS tracking.
- It does not measure actual passenger boarding or alighting.
- The ML model classifies service tiers; it does not predict real-time bus delays.
- The current prediction interface uses demonstration values for some model features.

## 🔮 Future Enhancements

- Integration of real-time bus GPS data.
- Live bus tracking and arrival information.
- Passenger demand analysis using actual passenger data.
- Improved machine learning models.
- Advanced route optimisation and interactive maps.

## 👩‍💻 Author

**Developed as an academic project by an Artificial Intelligence and Data Science student.**

## 📄 License

This project is developed for educational and academic purposes.

#OUTPUT:
