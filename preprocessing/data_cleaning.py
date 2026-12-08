
# CyberShield - Data Cleaning Module

import pandas as pd
from pathlib import Path

# Find the main CyberShield project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Define input and output file paths
input_file = PROJECT_ROOT / "dataset" / "sample_traffic.csv"
output_folder = PROJECT_ROOT / "dataset" / "processed"
output_file = output_folder / "cleaned_traffic.csv"

# Create processed folder if it does not exist
output_folder.mkdir(parents=True, exist_ok=True)


# STEP 1: Load dataset
data = pd.read_csv(input_file)

print("Original dataset:")
print(data)

print("\nOriginal dataset shape:", data.shape)


# STEP 2: Check missing values
print("\nMissing values before cleaning:")
print(data.isnull().sum())


# STEP 3: Remove duplicate records
data = data.drop_duplicates()

print("\nShape after removing duplicates:")
print(data.shape)


# STEP 4: Standardize protocol names
data["protocol"] = (
    data["protocol"]
    .astype("string")
    .str.strip()
    .str.upper()
)


# STEP 5: Convert numerical columns
data["port"] = pd.to_numeric(
    data["port"], errors="coerce"
)

data["traffic_volume"] = pd.to_numeric(
    data["traffic_volume"], errors="coerce"
)


# STEP 6: Remove records with missing required values
required_columns = [
    "source_ip",
    "destination_ip",
    "protocol",
    "port",
    "traffic_volume"
]

data = data.dropna(subset=required_columns)


# STEP 7: Display cleaned dataset
print("\nCleaned dataset:")
print(data)

print("\nMissing values after cleaning:")
print(data.isnull().sum())

print("\nFinal dataset shape:", data.shape)


# STEP 8: Save cleaned dataset
data.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", output_file)
