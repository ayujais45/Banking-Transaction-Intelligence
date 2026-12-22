
import pandas as pd
import os

# File paths
TRANSACTION_FILE = "data/cleaned/transactions_standardised.csv"
ACCOUNT_FILE = "data/raw/account_master.csv"
OUTPUT_FOLDER = "data/cleaned"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Load datasets
transactions = pd.read_csv(TRANSACTION_FILE)
accounts = pd.read_csv(ACCOUNT_FILE)

print("=" * 65)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - RECORD CLASSIFICATION")
print("=" * 65)

# Identify required fields that are missing
required_columns = [
    "transaction_id",
    "account_id",
    "transaction_date",
    "transaction_time",
    "transaction_amount",
    "transaction_type"
]

incomplete = transactions[required_columns].isnull().any(axis=1)

# Validate transaction amounts
transactions["transaction_amount"] = pd.to_numeric(
    transactions["transaction_amount"],
    errors="coerce"
)

invalid_amount = transactions["transaction_amount"] <= 0

# Validate transaction types
valid_types = ["Credit", "Debit"]

invalid_type = ~(
    transactions["transaction_type"]
    .astype(str)
    .str.strip()
    .str.title()
    .isin(valid_types)
)

# Validate account references
valid_account_ids = accounts["account_id"].dropna()

invalid_account = (
    transactions["account_id"].notna()
    & ~transactions["account_id"].isin(valid_account_ids)
)

# Identify duplicate transaction records
duplicate_records = transactions.duplicated(keep="first")

# Assign classification
transactions["record_status"] = "Valid"

# Incomplete records take priority when required information is missing
transactions.loc[incomplete, "record_status"] = "Incomplete"

# Other data-quality problems are classified as Invalid
invalid = (
    invalid_amount
    | invalid_type
    | invalid_account
    | duplicate_records
)

transactions.loc[
    invalid & ~incomplete,
    "record_status"
] = "Invalid"

# Display classification summary
print("\nRECORD CLASSIFICATION SUMMARY")

for status in ["Valid", "Invalid", "Incomplete"]:
    count = (transactions["record_status"] == status).sum()
    print(f"{status} records: {count}")

print("\nTOTAL TRANSACTIONS:", len(transactions))

print("\nCLASSIFICATION BREAKDOWN")
print(transactions["record_status"].value_counts())

# Save classified dataset
output_file = os.path.join(
    OUTPUT_FOLDER,
    "transactions_classified.csv"
)

transactions.to_csv(output_file, index=False)

print("\nSaved classified dataset:", output_file)

print("\nRECORD CLASSIFICATION COMPLETED")
print("=" * 65)
