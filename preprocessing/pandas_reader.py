
# CyberShield - Pandas Data Analysis

import pandas as pd

# Step 1: Read CSV file
data = pd.read_csv("dataset/sample_traffic.csv")

# Step 2: Display complete dataset
print("\n========== NETWORK TRAFFIC DATA ==========")
print(data)

# Step 3: Display first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(data.head())

# Step 4: Display dataset shape
print("\n========== DATASET SHAPE ==========")
print(data.shape)

# Step 5: Display column names
print("\n========== COLUMN NAMES ==========")
print(data.columns)

# Step 6: Display dataset information
print("\n========== DATASET INFORMATION ==========")
data.info()

# Step 7: Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(data.describe())

print(data["source_ip"])
print(data["protocol"])
print(data["traffic_volume"].mean())
print(data["traffic_volume"].max())
print(data["traffic_volume"].min())
print(data["protocol"].value_counts())