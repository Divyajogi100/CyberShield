
# CyberShield - Data Validation Module

import pandas as pd
import ipaddress
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

input_file = PROJECT_ROOT / "dataset" / "processed" / "cleaned_traffic.csv"
output_folder = PROJECT_ROOT / "dataset" / "processed"

valid_file = output_folder / "validated_traffic.csv"
invalid_file = output_folder / "invalid_traffic.csv"

output_folder.mkdir(parents=True, exist_ok=True)


# STEP 1: Load cleaned dataset
data = pd.read_csv(input_file)

print("Original records:", len(data))


# STEP 2: Standardize protocol names
data["protocol"] = (
    data["protocol"]
    .astype("string")
    .str.strip()
    .str.upper()
)


# STEP 3: Convert numerical columns
data["port"] = pd.to_numeric(data["port"], errors="coerce")
data["traffic_volume"] = pd.to_numeric(
    data["traffic_volume"], errors="coerce"
)


# STEP 4: Validate IP addresses
def is_valid_ip(value):
    try:
        ipaddress.ip_address(str(value).strip())
        return True
    except ValueError:
        return False


# STEP 5: Check each field
checks = pd.DataFrame({
    "valid_source_ip": data["source_ip"].apply(is_valid_ip),
    "valid_destination_ip": data["destination_ip"].apply(is_valid_ip),
    "valid_protocol": data["protocol"].notna() & data["protocol"].ne(""),
    "valid_port": data["port"].between(1, 65535),
    "valid_traffic_volume": (
        data["traffic_volume"].notna()
        & (data["traffic_volume"] >= 0)
    )
}, index=data.index)


# STEP 6: Separate valid and invalid records
valid_mask = checks.all(axis=1)

valid_data = data.loc[valid_mask].copy()
invalid_data = data.loc[~valid_mask].copy()

# Explain why each invalid record failed
if not invalid_data.empty:

    invalid_data["validation_errors"] = checks.loc[~valid_mask].apply(
        lambda row: ", ".join(row.index[~row]),
        axis=1
    )

else:
    invalid_data["validation_errors"] = pd.Series(
        index=invalid_data.index,
        dtype="string"
)


# STEP 7: Save results
valid_data.to_csv(valid_file, index=False)
invalid_data.to_csv(invalid_file, index=False)


# STEP 8: Display report
print("\n========== VALIDATION REPORT ==========")

print("Total records:", len(data))
print("Valid records:", len(valid_data))
print("Invalid records:", len(invalid_data))

print("\nValid records:")
print(valid_data)

print("\nInvalid records:")
print(invalid_data)

print("\nValidated dataset saved:", valid_file)
print("Invalid records saved:", invalid_file)
