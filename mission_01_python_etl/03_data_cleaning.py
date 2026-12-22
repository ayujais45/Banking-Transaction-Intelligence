
import pandas as pd
import os

RAW_FOLDER = "data/raw"

files = {
    "CUSTOMERS": "customer_master.csv",
    "ACCOUNTS": "account_master.csv",
    "TRANSACTIONS": "transaction_logs.csv",
    "BRANCHES": "branch_master.csv"
}

print("=" * 60)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - DUPLICATE RECORD ANALYSIS")
print("=" * 60)

total_duplicates = 0

for name, filename in files.items():

    path = os.path.join(RAW_FOLDER, filename)
    df = pd.read_csv(path)

    duplicate_count = df.duplicated().sum()
    total_duplicates += duplicate_count

    print("\n" + "-" * 60)
    print(name, "DATASET")
    print("Total records:", len(df))
    print("Duplicate records:", duplicate_count)

    if duplicate_count > 0:
        print("\nDuplicate rows:")
        print(df[df.duplicated(keep=False)])
    else:
        print("No duplicate records found.")

print("\n" + "=" * 60)
print("DUPLICATE ANALYSIS SUMMARY")
print("Total duplicate records:", total_duplicates)
print("DUPLICATE ANALYSIS COMPLETED")
print("=" * 60)
