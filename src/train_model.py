import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

print("Loading dataset...")

df = pd.read_csv("data/processed/TransitIQ_Master.csv.gz")

# Extract hour from GTFS arrival time
df["hour"] = df["arrival_time"].str.split(":").str[0].astype(int) % 24

# Features and target
features = [
    "route_short_name",
    "direction_id",
    "stop_sequence",
    "hour",
    "stop_lat",
    "stop_lon"
]

X = df[features]
y = df["service_tier"]

# Group split by trip to avoid same trip appearing in train and test
groups = df["trip_id"]

splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_idx, test_idx = next(splitter.split(X, y, groups))

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]
y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

# Preprocessing
preprocessor = ColumnTransformer([
    ("route", OneHotEncoder(handle_unknown="ignore"), ["route_short_name"]),
    ("numeric", StandardScaler(),
     ["direction_id", "stop_sequence", "hour", "stop_lat", "stop_lon"])
])

# Model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    ))
])

print("Training model...")
model.fit(X_train, y_train)

print("Evaluating model...")
predictions = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(y_test, predictions))

os.makedirs("outputs/models", exist_ok=True)
joblib.dump(model, "outputs/models/service_tier_model.pkl")

print("\nModel saved successfully!")
