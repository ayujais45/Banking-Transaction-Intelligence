
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Input files
raw_dir = BASE_DIR / "data" / "raw"
cleaned_dir = BASE_DIR / "data" / "cleaned"
reports_dir = BASE_DIR / "reports"

reports_dir.mkdir(parents=True, exist_ok=True)

# Load datasets
transactions_raw = pd.read_csv(raw_dir / "transaction_logs.csv")
accounts = pd.read_csv(raw_dir / "account_master.csv")
customers = pd.read_csv(raw_dir / "customer_master.csv")

transactions = pd.read_csv(
    cleaned_dir / "transactions_standardised.csv"
)
classified = pd.read_csv(
    cleaned_dir / "transactions_classified.csv"
)

# -----------------------------------
# PROCESSING SUMMARY
# -----------------------------------

total = len(classified)

category_counts = (
    classified["record_status"]
    .value_counts()
    .reindex(["Valid", "Invalid", "Incomplete"], fill_value=0)
)

processing_summary = pd.DataFrame({
    "record_category": category_counts.index,
    "record_count": category_counts.values
})

processing_summary["percentage"] = (
    processing_summary["record_count"] / total * 100
).round(2)

processing_summary.loc[len(processing_summary)] = [
    "Total",
    total,
    100.00
]

processing_summary.to_csv(
    reports_dir / "processing_summary.csv",
    index=False
)

# -----------------------------------
# DATA QUALITY REPORT
# -----------------------------------

numeric_amount = pd.to_numeric(
    transactions["transaction_amount"],
    errors="coerce"
)

valid_types = ["Credit", "Debit"]
transaction_types = (
    transactions["transaction_type"]
    .astype(str).str.strip().str.title()
)

quality_checks = [
    ("Duplicate transaction records",
     len(transactions_raw),
     int(transactions_raw.duplicated().sum())),

    ("Missing or invalid transaction account references",
     len(transactions),
     int((~transactions["account_id"].isin(accounts["account_id"])).sum())),

    ("Missing or invalid account customer references",
     len(accounts),
     int((~accounts["customer_id"].isin(customers["customer_id"])).sum())),

    ("Missing or non-numeric transaction amounts",
     len(transactions),
     int(numeric_amount.isna().sum())),

    ("Zero or negative transaction amounts",
     len(transactions),
     int((numeric_amount <= 0).sum())),

    ("Invalid transaction types",
     len(transactions),
     int((~transaction_types.isin(valid_types)).sum())),

    ("Invalid transaction dates",
     len(transactions),
     int(pd.to_datetime(
         transactions["transaction_date"],
         format="%Y-%m-%d",
         errors="coerce"
     ).isna().sum())),

    ("Invalid transaction times",
     len(transactions),
     int((~transactions["transaction_time"].astype(str)
          .str.fullmatch(r"\d{2}:\d{2}:\d{2}")).sum()))
]

quality_report = pd.DataFrame(
    quality_checks,
    columns=["quality_check", "records_checked", "issue_count"]
)

quality_report["status"] = quality_report["issue_count"].apply(
    lambda count: "Passed" if count == 0 else "Issues Found"
)

quality_report.to_csv(
    reports_dir / "data_quality_report.csv",
    index=False
)

# -----------------------------------
# DISPLAY RESULTS
# -----------------------------------

print("=" * 55)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - DATA PROCESSING SUMMARY")
print("=" * 55)

print("\nPROCESSING SUMMARY")
print(processing_summary.to_string(index=False))

print("\nDATA QUALITY REPORT")
print(quality_report.to_string(index=False))

print("\nReports generated successfully:")
print("1. reports/processing_summary.csv")
print("2. reports/data_quality_report.csv")

print("\nMISSION 01 PROCESSING SUMMARY COMPLETED")
