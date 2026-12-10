
# CyberShield - Understanding ML Features

import pandas as pd
from pathlib import Path

# Project location
PROJECT_ROOT = Path(__file__).resolve().parents[1]

input_file = (
    PROJECT_ROOT / "dataset" / "processed"
    / "feature_engineered_traffic.csv"
)

# Load feature-engineered dataset
data = pd.read_csv(input_file)

# Display dataset
print("CYBERSHIELD - ML DATASET")
print(data.head())

# Identify features
X = data[
    [
        "port",
        "traffic_volume",
        "protocol_TCP",
        "protocol_UDP",
        "protocol_HTTP"
    ]
]

print("\nFEATURES (X):")
print(X)

# Check data types
print("\nFEATURE DATA TYPES:")
print(X.dtypes)

# Check whether a target label exists
if "label" in data.columns:
    y = data["label"]
    print("\nTARGET LABELS:")
    print(y)
else:
    print("\nNo target label found.")
    print("A labelled dataset is required for supervised training.")

print("\nML dataset inspection completed!")
