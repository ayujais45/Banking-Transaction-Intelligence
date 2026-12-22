
import pandas as pd
from math import radians, sin, cos, sqrt, atan2

df = pd.read_csv("cleaned_transactions.csv")

df["transaction_datetime"] = pd.to_datetime(
    df["transaction_datetime"], errors="coerce"
)

df = df.dropna(subset=[
    "account_id",
    "transaction_datetime",
    "transaction_location"
])

# City coordinates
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

    a = (
        sin((lat2-lat1)/2)**2
        + cos(lat1)*cos(lat2)*sin((lon2-lon1)/2)**2
    )

    return 6371 * 2 * atan2(sqrt(a), sqrt(1-a))


# R04 validation
r04_matches = []

for account_id, group in df.sort_values(
    "transaction_datetime"
).groupby("account_id"):

    records = list(group.iterrows())

    for i in range(len(records)):
        idx1, first = records[i]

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

            distance = calculate_distance(
                str(first["transaction_location"]).strip(),
                str(second["transaction_location"]).strip()
            )

            if distance is not None and distance >= 500:
                r04_matches.append({
                    "account_id": account_id,
                    "first_transaction": first["transaction_id"],
                    "second_transaction": second["transaction_id"],
                    "distance_km": round(distance, 2),
                    "time_difference_minutes": round(seconds / 60, 2)
                })


# R05 validation
r05_matches = []

for account_id, group in df.sort_values(
    "transaction_datetime"
).groupby("account_id"):

    records = list(group.iterrows())

    for i, (_, success) in enumerate(records):

        if str(success["transaction_status"]).strip().lower() != "success":
            continue

        failures = []

        for _, previous in records[:i]:

            seconds = (
                success["transaction_datetime"]
                - previous["transaction_datetime"]
            ).total_seconds()

            if 0 <= seconds <= 1800:
                if str(previous["transaction_status"]).strip().lower() == "failed":
                    failures.append(previous["transaction_id"])

        if len(failures) >= 3:
            r05_matches.append({
                "account_id": account_id,
                "successful_transaction": success["transaction_id"],
                "failed_transactions": failures
            })


print("\n========== R04 VALIDATION ==========")
print("Matching transaction pairs:", len(r04_matches))
for match in r04_matches[:10]:
    print(match)

print("\n========== R05 VALIDATION ==========")
print("Matching successful transactions:", len(r05_matches))
for match in r05_matches[:10]:
    print(match)
