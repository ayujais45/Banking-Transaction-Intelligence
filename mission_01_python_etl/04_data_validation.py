
import pandas as pd

RAW_FOLDER = "data/raw"

# Load datasets
customers = pd.read_csv(f"{RAW_FOLDER}/customer_master.csv")
accounts = pd.read_csv(f"{RAW_FOLDER}/account_master.csv")
transactions = pd.read_csv(f"{RAW_FOLDER}/transaction_logs.csv")

print("=" * 65)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - MISSING REFERENCE ANALYSIS")
print("=" * 65)

# Check account references in transactions
missing_transaction_accounts = transactions[
    ~transactions["account_id"].isin(accounts["account_id"])
]

# Check customer references in accounts
missing_account_customers = accounts[
    ~accounts["customer_id"].isin(customers["customer_id"])
]

print("\n1. TRANSACTION ACCOUNT REFERENCE CHECK")
print("Total transactions:", len(transactions))
print("Missing account references:", len(missing_transaction_accounts))

if len(missing_transaction_accounts) > 0:
    print(missing_transaction_accounts[["transaction_id", "account_id"]])
else:
    print("All transaction account references are valid.")

print("\n2. ACCOUNT CUSTOMER REFERENCE CHECK")
print("Total accounts:", len(accounts))
print("Missing customer references:", len(missing_account_customers))

if len(missing_account_customers) > 0:
    print(missing_account_customers[["account_id", "customer_id"]])
else:
    print("All account customer references are valid.")

print("\n" + "=" * 65)
print("MISSING REFERENCE ANALYSIS COMPLETED")
print("=" * 65)
