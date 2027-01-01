import csv
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]

with open(ROOT / "data/raw/customers.csv",
          encoding="utf-8") as file:
    customers = list(csv.DictReader(file))

customer_ids = [row["customer_id"] for row in customers]

# 1. Duplicate check
duplicates = len(customer_ids) - len(set(customer_ids))

# 2. Missing value check
missing = sum(
    any(not value or not value.strip()
        for value in row.values())
    for row in customers
)

# 3. Age validation
invalid_age = 0

for row in customers:
    try:
        if not 18 <= int(row["age"]) <= 75:
            invalid_age += 1
    except (ValueError, TypeError):
        invalid_age += 1

# 4. Membership validation
valid_memberships = {"Basic", "Silver", "Gold", "Premium"}

invalid_membership = sum(
    row["membership_type"] not in valid_memberships
    for row in customers
)

# 5. Date validation
invalid_dates = 0

for row in customers:
    try:
        signup = date.fromisoformat(row["signup_date"])
        updated = date.fromisoformat(row["updated_at"])

        if updated < signup or updated > date.today():
            invalid_dates += 1
    except (ValueError, TypeError):
        invalid_dates += 1

# Validation report
checks = {
    "Duplicate IDs": duplicates,
    "Rows with missing values": missing,
    "Invalid ages": invalid_age,
    "Invalid memberships": invalid_membership,
    "Invalid dates": invalid_dates
}

print(f"Total records: {len(customers)}")

for check, count in checks.items():
    status = "PASS" if count == 0 else "FAIL"
    print(f"{check}: {count} - {status}")

if all(count == 0 for count in checks.values()):
    print("Data quality validation successful.")
else:
    raise SystemExit("Data quality validation failed.")
