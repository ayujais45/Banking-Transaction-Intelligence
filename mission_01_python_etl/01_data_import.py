
import pandas as pd
import os

# Define the raw data folder
RAW_FOLDER = "data/raw"

# Dataset file paths
files = {
    "customers": "customer_master.csv",
    "accounts": "account_master.csv",
    "transactions": "transaction_logs.csv",
    "branches": "branch_master.csv"
}

# Import all datasets
datasets = {}

print("=" * 55)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - DATA IMPORT")
print("=" * 55)

for dataset_name, filename in files.items():
    file_path = os.path.join(RAW_FOLDER, filename)

    if os.path.exists(file_path):
        datasets[dataset_name] = pd.read_csv(file_path)

        print(f"\n{dataset_name.upper()} DATASET IMPORTED")
        print("Rows:", len(datasets[dataset_name]))
        print("Columns:", len(datasets[dataset_name].columns))
        print("Status: SUCCESS")
    else:
        print(f"\nERROR: {filename} not found!")

print("\n" + "=" * 55)
print("DATA IMPORT COMPLETED")
print("=" * 55)
