
# CyberShield - Exploratory Data Analysis

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Define project paths

PROJECT_ROOT = Path(__file__).resolve().parents[1]

input_file = (
    PROJECT_ROOT / "dataset" / "processed"
    / "validated_traffic.csv"
)

report_folder = PROJECT_ROOT / "reports"
report_folder.mkdir(parents=True, exist_ok=True)


# STEP 2: Load validated dataset

data = pd.read_csv(input_file)

if data.empty:
    raise ValueError("No valid records found for analysis.")

print("========== CYBERSHIELD EDA ==========")

# STEP 3: Understand the dataset

print("\nDataset information:")
data.info()

print("\nFirst five records:")
print(data.head())

print("\nDataset shape:")
print(data.shape)


# STEP 4: Statistical analysis

print("\nStatistical summary:")
print(data.describe())

# STEP 5: Protocol analysis

print("\nProtocol distribution:")

protocol_counts = data["protocol"].value_counts()

print(protocol_counts)


# STEP 6: Traffic volume analysis

print("\nTraffic volume statistics:")

average_traffic = data["traffic_volume"].mean()
maximum_traffic = data["traffic_volume"].max()
minimum_traffic = data["traffic_volume"].min()

print("Average traffic:", average_traffic)
print("Maximum traffic:", maximum_traffic)
print("Minimum traffic:", minimum_traffic)


# STEP 7: Create protocol distribution chart

plt.figure(figsize=(8, 5))

protocol_counts.plot(kind="bar")

plt.title("Network Protocol Distribution")
plt.xlabel("Protocol")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(report_folder / "protocol_distribution.png")
plt.close()


# STEP 8: Create traffic distribution chart

plt.figure(figsize=(8, 5))

data["traffic_volume"].plot(kind="hist", bins=5 ,  edgecolor="black")

plt.title("Network Traffic Volume Distribution")
plt.xlabel("Traffic Volume")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(report_folder / "traffic_distribution.png")
plt.close()


# STEP 9: Save analysis summary

summary = {
    "total_records": len(data),
    "average_traffic": average_traffic,
    "maximum_traffic": maximum_traffic,
    "minimum_traffic": minimum_traffic
}

summary_data = pd.DataFrame([summary])

summary_data.to_csv(
    report_folder / "traffic_summary.csv",
    index=False
)


# STEP 10: Completion message

print("\nEDA completed successfully!")
print("Reports saved in:", report_folder)
