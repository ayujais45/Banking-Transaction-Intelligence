
import pandas as pd
import numpy as np
from pathlib import Path
from math import radians, sin, cos, sqrt, atan2

# ============================================================
# STEP 1: PROJECT SETUP AND DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

customers = pd.read_csv(BASE_DIR / "customer_master.csv")
accounts = pd.read_csv(BASE_DIR / "account_master.csv")
transactions = pd.read_csv(BASE_DIR / "transaction_logs.csv")
branches = pd.read_csv(BASE_DIR / "branch_master.csv")

print("\n========== BANKING DATASET SUMMARY ==========")
print("Customer Master:", customers.shape)
print("Account Master:", accounts.shape)
print("Transaction Logs:", transactions.shape)
print("Branch Master:", branches.shape)

# ============================================================
# STEP 2: DATA QUALITY CHECKS
# ============================================================

print("\n========== DATA QUALITY REPORT ==========")

datasets = {
    "Customers": customers,
    "Accounts": accounts,
    "Transactions": transactions,
    "Branches": branches
}

for name, df in datasets.items():
    print(f"\n{name}")
    print("Missing values:")
    print(df.isnull().sum())
    print("Duplicate rows:", df.duplicated().sum())

# ============================================================
# STEP 3: CLEAN TRANSACTION DATA
# ============================================================

print("\n========== CLEANING TRANSACTION DATA ==========")

cleaned_transactions = transactions.copy()

cleaned_transactions = cleaned_transactions.drop_duplicates()

cleaned_transactions = cleaned_transactions.dropna(
    subset=["transaction_id"]
)

cleaned_transactions["transaction_amount"] = pd.to_numeric(
    cleaned_transactions["transaction_amount"],
    errors="coerce"
)

cleaned_transactions["data_quality_status"] = "Valid"

# Invalid or missing amounts
cleaned_transactions.loc[
    cleaned_transactions["transaction_amount"].isna(),
    "data_quality_status"
] = "Invalid - Missing or Non-numeric Amount"

cleaned_transactions.loc[
    cleaned_transactions["transaction_amount"] < 0,
    "data_quality_status"
] = "Invalid - Negative Amount"

cleaned_transactions.loc[
    cleaned_transactions["transaction_amount"] == 0,
    "data_quality_status"
] = "Invalid - Zero Amount"

# Missing account IDs
cleaned_transactions.loc[
    cleaned_transactions["account_id"].isna(),
    "data_quality_status"
] = "Incomplete - Missing Account ID"

print("\nData quality status:")
print(cleaned_transactions["data_quality_status"].value_counts())

# ============================================================
# STEP 4: ACCOUNT REFERENCE VALIDATION
# ============================================================

print("\n========== ACCOUNT REFERENCE VALIDATION ==========")

valid_account_ids = set(accounts["account_id"].dropna())

cleaned_transactions["account_reference_status"] = "Valid"

cleaned_transactions.loc[
    cleaned_transactions["account_id"].isna(),
    "account_reference_status"
] = "Missing Account ID"

cleaned_transactions.loc[
    cleaned_transactions["account_id"].notna()
    & ~cleaned_transactions["account_id"].isin(valid_account_ids),
    "account_reference_status"
] = "Unmatched Account ID"

print(cleaned_transactions["account_reference_status"].value_counts())

# ============================================================
# STEP 5: TIMESTAMP PREPARATION
# ============================================================

print("\n========== TIMESTAMP PREPARATION ==========")

normalized_time = (
    cleaned_transactions["transaction_time"]
    .astype(str)
    .str.strip()
    .str.replace(".", ":", regex=False)
)

parsed_dates = pd.to_datetime(
    cleaned_transactions["transaction_date"].astype(str).str.strip(),
    format="mixed",
    dayfirst=False,
    errors="coerce"
)

parsed_times = pd.to_datetime(
    normalized_time,
    format="mixed",
    errors="coerce"
)

combined_datetime = (
    parsed_dates.dt.strftime("%Y-%m-%d")
    + " "
    + parsed_times.dt.strftime("%H:%M:%S")
)

cleaned_transactions["transaction_datetime"] = pd.to_datetime(
    combined_datetime,
    errors="coerce"
)

print("Total transactions:", len(cleaned_transactions))
print(
    "Valid timestamps:",
    cleaned_transactions["transaction_datetime"].notna().sum()
)
print(
    "Invalid timestamps:",
    cleaned_transactions["transaction_datetime"].isna().sum()
)

# ============================================================
# STEP 6: SAVE CLEANED DATASET
# ============================================================

cleaned_transactions = cleaned_transactions.sort_values(
    "transaction_datetime"
)

cleaned_transactions.to_csv(
    BASE_DIR / "cleaned_transactions.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

# ============================================================
# STEP 7: PREPARE VALID TRANSACTIONS FOR DETECTION
# ============================================================

print("\n========== VALID TRANSACTION FILTER ==========")

valid_tx = cleaned_transactions[
    (cleaned_transactions["data_quality_status"] == "Valid")
    & (cleaned_transactions["account_reference_status"] == "Valid")
    & (cleaned_transactions["transaction_datetime"].notna())
    & (cleaned_transactions["transaction_amount"] > 0)
].copy()

valid_tx = valid_tx.sort_values(
    ["account_id", "transaction_datetime"]
)

print("Total cleaned transactions:", len(cleaned_transactions))
print("Valid transactions for detection:", len(valid_tx))
print(
    "Excluded transactions:",
    len(cleaned_transactions) - len(valid_tx)
)

# ============================================================
# STEP 8: INITIALIZE ALERTS
# ============================================================

alerts = []

# ============================================================
# RULE R01: HIGH VALUE TRANSACTIONS
# ============================================================

print("\n========== RULE R01: HIGH VALUE TRANSACTIONS ==========")

HIGH_VALUE_THRESHOLD = 100000
HIGH_RISK_THRESHOLD = 500000

high_value_transactions = valid_tx[
    valid_tx["transaction_amount"] > HIGH_VALUE_THRESHOLD
].copy()

for _, row in high_value_transactions.iterrows():

    risk = (
        "High"
        if row["transaction_amount"] >= HIGH_RISK_THRESHOLD
        else "Medium"
    )

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R01",
        "risk_category": risk,
        "reason": "Transaction amount exceeds the high-value threshold"
    })

print("High-value threshold:", HIGH_VALUE_THRESHOLD)
print("High-risk threshold:", HIGH_RISK_THRESHOLD)
print("Transactions detected:", len(high_value_transactions))

# ============================================================
# RULE R02: MULTIPLE TRANSACTIONS WITHIN 10 MINUTES
# ============================================================

print("\n========== RULE R02: RAPID TRANSACTIONS ==========")

rapid_transactions = valid_tx.copy()

rapid_transaction_ids = set()

for account_id, group in rapid_transactions.groupby("account_id"):

    records = list(group.iterrows())

    for i in range(len(records)):

        current_idx, current = records[i]

        for j in range(i + 1, len(records)):

            previous_idx, previous = records[j]

            time_difference = (
                previous["transaction_datetime"]
                - current["transaction_datetime"]
            ).total_seconds()

            if time_difference > 600:
                break

            if 0 < time_difference <= 600:
                rapid_transaction_ids.add(current_idx)
                rapid_transaction_ids.add(previous_idx)

rapid_alerts = rapid_transactions.loc[
    list(rapid_transaction_ids)
].copy()

for _, row in rapid_alerts.iterrows():

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R02",
        "risk_category": "Low",
        "reason": "Multiple transactions detected within 10 minutes"
    })

print("Transactions detected:", len(rapid_alerts))

# ============================================================
# RULE R03: MORE THAN 10 TRANSACTIONS PER ACCOUNT PER DAY
# ============================================================

print("\n========== RULE R03: EXCESSIVE DAILY TRANSACTIONS ==========")

valid_tx["transaction_day"] = (
    valid_tx["transaction_datetime"].dt.date
)

daily_counts = valid_tx.groupby(
    ["account_id", "transaction_day"]
).size().reset_index(name="transaction_count")

excessive_activity = daily_counts[
    daily_counts["transaction_count"] > 10
]

for _, item in excessive_activity.iterrows():

    matching = valid_tx[
        (valid_tx["account_id"] == item["account_id"])
        & (valid_tx["transaction_day"] == item["transaction_day"])
    ]

    for _, row in matching.iterrows():

        alerts.append({
            "transaction_id": row["transaction_id"],
            "account_id": row["account_id"],
            "amount": row["transaction_amount"],
            "detection_rule": "R03",
            "risk_category": "Medium",
            "reason": "More than 10 transactions in one day"
        })

print("Account-days detected:", len(excessive_activity))

# ============================================================
# RULE R04: DISTANT LOCATION TRANSACTIONS
# ============================================================

print("\n========== RULE R04: DISTANT LOCATION TRANSACTIONS ==========")

city_coordinates = {
    "Mumbai": (19.0760, 72.8777),
    "New Delhi": (28.6139, 77.2090),
    "Vijayawada": (16.5062, 80.6480),
    "Bengaluru": (12.9716, 77.5946),
    "Hyderabad": (17.3850, 78.4867),
    "Chennai": (13.0827, 80.2707),
    "Pune": (18.5204, 73.8567),
    "Visakhapatnam": (17.6868, 83.2185)
}


def calculate_distance(city1, city2):

    if city1 not in city_coordinates or city2 not in city_coordinates:
        return None

    lat1, lon1 = city_coordinates[city1]
    lat2, lon2 = city_coordinates[city2]

    lat1, lon1, lat2, lon2 = map(
        radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    return 6371 * 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )


location_tx = valid_tx.sort_values(
    ["account_id", "transaction_datetime"]
)

r04_ids = set()

for account_id, group in location_tx.groupby("account_id"):

    records = list(group.iterrows())

    for i in range(len(records)):

        idx1, first = records[i]

        city1 = str(first["transaction_location"]).strip()

        for j in range(i + 1, len(records)):

            idx2, second = records[j]

            seconds = (
                second["transaction_datetime"]
                - first["transaction_datetime"]
            ).total_seconds()

            if seconds > 3600:
                break

            if seconds <= 0:
                continue

            city2 = str(second["transaction_location"]).strip()

            distance = calculate_distance(city1, city2)

            if distance is not None and distance >= 500:

                r04_ids.add(idx1)
                r04_ids.add(idx2)

for idx in r04_ids:

    row = location_tx.loc[idx]

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R04",
        "risk_category": "High",
        "reason": "Transactions from locations at least 500 km apart within 60 minutes"
    })

print("Transactions detected:", len(r04_ids))

# ============================================================
# RULE R05: THREE OR MORE FAILED TRANSACTIONS FOLLOWED BY SUCCESS
# ============================================================

print("\n========== RULE R05: FAILED THEN SUCCESSFUL ==========")

r05_ids = set()

for account_id, group in valid_tx.sort_values(
    "transaction_datetime"
).groupby("account_id"):

    records = list(group.iterrows())

    for i, (success_idx, success_row) in enumerate(records):

        if str(success_row["transaction_status"]).strip().lower() != "success":
            continue

        previous_failures = []

        for previous_idx, previous_row in records[:i]:

            difference = (
                success_row["transaction_datetime"]
                - previous_row["transaction_datetime"]
            ).total_seconds()

            if difference > 1800:
                continue

            if (
                difference >= 0
                and str(previous_row["transaction_status"]).strip().lower()
                == "failed"
            ):
                previous_failures.append(previous_idx)

        if len(previous_failures) >= 3:

            r05_ids.add(success_idx)
            r05_ids.update(previous_failures)

for idx in r05_ids:

    row = valid_tx.loc[idx]

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R05",
        "risk_category": "High",
        "reason": "Three or more failed transactions followed by success within 30 minutes"
    })

print("Transactions detected:", len(r05_ids))

# ============================================================
# RULE R06: INACTIVE OR BLOCKED ACCOUNT ACTIVITY
# ============================================================

print("\n========== RULE R06: INACTIVE/BLOCKED ACCOUNT ACTIVITY ==========")

account_status_lookup = accounts.set_index(
    "account_id"
)["account_status"].to_dict()

r06_tx = valid_tx.copy()

r06_tx["account_status"] = (
    r06_tx["account_id"]
    .map(account_status_lookup)
    .fillna("")
    .astype(str)
    .str.strip()
    .str.lower()
)

inactive_blocked = r06_tx[
    r06_tx["account_status"].isin(["inactive", "blocked"])
]

for _, row in inactive_blocked.iterrows():

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R06",
        "risk_category": "High",
        "reason": "Transaction attempted on an inactive or blocked account"
    })

print("Transactions detected:", len(inactive_blocked))

# ============================================================
# RULE R07: UNUSUALLY HIGH DEBIT
# ============================================================

print("\n========== RULE R07: UNUSUALLY HIGH DEBIT ==========")

r07_ids = set()

for account_id, group in valid_tx.sort_values(
    "transaction_datetime"
).groupby("account_id"):

    previous_successful_debits = []

    for idx, row in group.iterrows():

        transaction_type = str(
            row["transaction_type"]
        ).strip().lower()

        transaction_status = str(
            row["transaction_status"]
        ).strip().lower()

        amount = row["transaction_amount"]

        if (
            transaction_type == "debit"
            and transaction_status == "success"
            and amount > 0
        ):

            if len(previous_successful_debits) >= 5:

                historical_average = np.mean(
                    previous_successful_debits
                )

                if amount > 2.5 * historical_average:
                    r07_ids.add(idx)

            previous_successful_debits.append(amount)

for idx in r07_ids:

    row = valid_tx.loc[idx]

    alerts.append({
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["transaction_amount"],
        "detection_rule": "R07",
        "risk_category": "Medium",
        "reason": "Debit exceeds 2.5 times the historical average"
    })

print("Transactions detected:", len(r07_ids))

# ============================================================
# STEP 9: COMBINE AND EXPORT ALL ALERTS
# ============================================================

print("\n========== FINAL SUSPICIOUS ACTIVITY REPORT ==========")

alerts_df = pd.DataFrame(
    alerts,
    columns=[
        "transaction_id",
        "account_id",
        "amount",
        "detection_rule",
        "risk_category",
        "reason"
    ]
)

if not alerts_df.empty:

    alerts_df = alerts_df.drop_duplicates(
        subset=["transaction_id", "detection_rule"]
    )

    alerts_df = alerts_df.sort_values(
        ["detection_rule", "transaction_id"]
    ).reset_index(drop=True)

    alerts_df.to_csv(
        BASE_DIR / "suspicious_activity_report.csv",
        index=False
    )

    print("Total alert records:", len(alerts_df))

    print("\nAlerts by detection rule:")
    print(
        alerts_df["detection_rule"]
        .value_counts()
        .sort_index()
    )

    print("\nAlerts by risk category:")
    print(alerts_df["risk_category"].value_counts())

    print("\nFirst 20 alerts:")
    print(alerts_df.head(20).to_string(index=False))

else:

    print("No suspicious activity detected.")

    alerts_df.to_csv(
        BASE_DIR / "suspicious_activity_report.csv",
        index=False
    )

print("\nReport saved successfully!")

# ============================================================
# STEP 10: R06 VERIFICATION
# ============================================================

print("\n========== R06 VERIFICATION ==========")

inactive_accounts = accounts[
    accounts["account_status"]
    .astype(str)
    .str.strip()
    .str.lower()
    .isin(["inactive", "blocked"])
]

print("\nInactive and Blocked Accounts:")
print(
    inactive_accounts[
        ["account_id", "account_status"]
    ].to_string(index=False)
)

print("\nR06 alerts per account:")

print(
    alerts_df[alerts_df["detection_rule"] == "R06"]
    .groupby("account_id")
    .size()
)

print("\n========== R06 VERIFICATION COMPLETED ==========")

# ============================================================
# STEP 11: ACCOUNT-LEVEL RISK SUMMARY
# ============================================================

print("\n========== ACCOUNT-LEVEL RISK SUMMARY ==========")

risk_priority = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}

if not alerts_df.empty:

    account_risk = alerts_df.copy()

    account_risk["risk_score"] = (
        account_risk["risk_category"].map(risk_priority)
    )

    risk_summary = account_risk.groupby("account_id").agg(
        total_alerts=("transaction_id", "count"),
        unique_transactions=("transaction_id", "nunique"),
        highest_risk_score=("risk_score", "max")
    ).reset_index()

    risk_summary["overall_risk"] = (
        risk_summary["highest_risk_score"].map({
            1: "Low",
            2: "Medium",
            3: "High"
        })
    )

    risk_summary = risk_summary.drop(
        columns=["highest_risk_score"]
    )

    risk_summary = risk_summary.sort_values(
        ["total_alerts", "account_id"],
        ascending=[False, True]
    )

else:

    risk_summary = pd.DataFrame(
        columns=[
            "account_id",
            "total_alerts",
            "unique_transactions",
            "overall_risk"
        ]
    )

risk_summary.to_csv(
    BASE_DIR / "account_risk_summary.csv",
    index=False
)

print(risk_summary.to_string(index=False))

print("\nAccount risk summary saved successfully!")

# ============================================================
# STEP 12: FINAL PROJECT SUMMARY
# ============================================================

print("\n========== MISSION 04 FINAL SUMMARY ==========")

print("Total source transactions:", len(transactions))
print("Cleaned transactions:", len(cleaned_transactions))
print("Valid transactions analyzed:", len(valid_tx))
print("Total suspicious alert records:", len(alerts_df))

print(
    "High-risk alerts:",
    (alerts_df["risk_category"] == "High").sum()
)

print(
    "Medium-risk alerts:",
    (alerts_df["risk_category"] == "Medium").sum()
)

print(
    "Low-risk alerts:",
    (alerts_df["risk_category"] == "Low").sum()
)

print(
    "Flagged accounts:",
    alerts_df["account_id"].nunique()
)

print("\nGenerated files:")
print("1. cleaned_transactions.csv")
print("2. suspicious_activity_report.csv")
print("3. account_risk_summary.csv")

print("\n========== DETECTION ENGINE COMPLETED SUCCESSFULLY ==========")
