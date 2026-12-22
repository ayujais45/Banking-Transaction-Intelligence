
import pandas as pd
import os
from datetime import datetime

RAW_FILE = "data/raw/transaction_logs.csv"
OUTPUT_FOLDER = "data/cleaned"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

df = pd.read_csv(RAW_FILE)

print("=" * 60)
print("BANKING TRANSACTION INTELLIGENCE")
print("MISSION 01 - DATE AND TIME STANDARDISATION")
print("=" * 60)

# Preserve original values for comparison
original_dates = df["transaction_date"].copy()
original_times = df["transaction_time"].copy()


# Convert mixed date formats into YYYY-MM-DD
def standardise_date(value):
    if pd.isna(value):
        return pd.NaT

    value = str(value).strip()

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%d-%b-%Y",
        "%d-%B-%Y"
    ]

    for fmt in formats:
        try:
            return pd.to_datetime(
                datetime.strptime(value, fmt)
            )
        except ValueError:
            continue

    return pd.NaT


# Convert mixed time formats into HH:MM:SS
def standardise_time(value):
    if pd.isna(value):
        return pd.NaT

    value = str(value).strip()

    # Convert HH.MM into HH:MM
    if "." in value and ":" not in value:
        value = value.replace(".", ":")

    formats = [
        "%H:%M:%S",
        "%H:%M",
        "%I:%M %p",
        "%I:%M:%S %p"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).time()
        except ValueError:
            continue

    return pd.NaT


# Apply standardisation
df["transaction_date"] = (
    original_dates.apply(standardise_date)
)

df["transaction_time"] = (
    original_times.apply(standardise_time)
)

# Format standardised values
df["transaction_date"] = (
    df["transaction_date"].apply(
        lambda x: x.strftime("%Y-%m-%d") if pd.notna(x) else None
    )
)

df["transaction_time"] = (
    df["transaction_time"].apply(
        lambda x: x.strftime("%H:%M:%S") if pd.notna(x) else None
    )
)

print("\nBEFORE STANDARDISATION")
print(pd.DataFrame({
    "Date": original_dates.head(10),
    "Time": original_times.head(10)
}))

print("\nAFTER STANDARDISATION")
print(df[["transaction_date", "transaction_time"]].head(10))

print("\nCONVERSION CHECK")
print("Invalid dates:", df["transaction_date"].isna().sum())
print("Invalid times:", df["transaction_time"].isna().sum())

# Show unconverted original values
print("\nUNCONVERTED DATE VALUES")
print(original_dates[df["transaction_date"].isna()].value_counts(dropna=False))

print("\nUNCONVERTED TIME VALUES")
print(original_times[df["transaction_time"].isna()].value_counts(dropna=False))

# Save standardised dataset
output_file = os.path.join(
    OUTPUT_FOLDER,
    "transactions_standardised.csv"
)

df.to_csv(output_file, index=False)

print("\nSaved file:", output_file)
print("\nDATE AND TIME STANDARDISATION COMPLETED")
print("=" * 60)
