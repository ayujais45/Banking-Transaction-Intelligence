
import pandas as pd

RAW_FILE = "data/raw/transaction_logs.csv"

# Load transaction dataset
df = pd.read_csv(RAW_FILE)

print("=" * 65)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - TRANSACTION VALIDATION")
print("=" * 65)

# Convert amount column to numeric
df["transaction_amount"] = pd.to_numeric(
    df["transaction_amount"], errors="coerce"
)

# Check missing amounts
missing_amounts = df["transaction_amount"].isna()

# Check zero or negative amounts
non_positive_amounts = df["transaction_amount"] <= 0

# Check invalid transaction types
valid_types = ["Credit", "Debit"]

invalid_types = ~(
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.title()
    .isin(valid_types)
)

# Display validation results
print("\n1. TRANSACTION AMOUNT VALIDATION")
print("Total transactions:", len(df))
print("Missing or non-numeric amounts:", missing_amounts.sum())
print("Zero or negative amounts:", non_positive_amounts.sum())

print("\n2. TRANSACTION TYPE VALIDATION")
print("Valid transaction types:", valid_types)
print("Invalid transaction types:", invalid_types.sum())

print("\n3. INVALID TRANSACTION AMOUNTS")
print(df.loc[
    missing_amounts | non_positive_amounts,
    ["transaction_id", "transaction_amount"]
].to_string(index=False))

print("\n4. INVALID TRANSACTION TYPES")
print(df.loc[
    invalid_types,
    ["transaction_id", "transaction_type"]
].to_string(index=False))

# Save validation results
print("\n" + "=" * 65)
print("TRANSACTION VALIDATION COMPLETED")
print("=" * 65)
