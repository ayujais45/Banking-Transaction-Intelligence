
import pandas as pd
import os

RAW_FOLDER = "data/raw"

files = {
    "CUSTOMERS": "customer_master.csv",
    "ACCOUNTS": "account_master.csv",
    "TRANSACTIONS": "transaction_logs.csv",
    "BRANCHES": "branch_master.csv"
}

print("=" * 65)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - DATA EXPLORATION")
print("=" * 65)

for name, filename in files.items():

    path = os.path.join(RAW_FOLDER, filename)
    df = pd.read_csv(path)

    print("\n" + "=" * 65)
    print(name, "DATASET")
    print("=" * 65)

    print("\n1. DATASET SHAPE")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\n2. COLUMN NAMES")
    print(list(df.columns))

    print("\n3. DATA TYPES")
    print(df.dtypes)

    print("\n4. FIRST FIVE RECORDS")
    print(df.head())

    print("\n5. MISSING VALUES")
    print(df.isnull().sum())

    print("\n6. DUPLICATE RECORDS")
    print(df.duplicated().sum())

print("\n" + "=" * 65)
print("DATA EXPLORATION COMPLETED")
print("=" * 65)
