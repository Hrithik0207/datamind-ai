import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

datasets = {
    "customers.csv": (10000, "customer_id"),
    "products.csv": (20, "product_id"),
    "transactions.csv": (500000, "transaction_id"),
    "campaigns.csv": (100, "campaign_id"),
    "campaign_responses.csv": (50000, "response_id"),
    "feedback.jsonl": (10000, "feedback_id"),
    "customer_activity.jsonl": (100000, "activity_id"),
    "business_documents.jsonl": (30, "document_id")
}


def read_records(filename):
    with open(RAW / filename, encoding="utf-8") as file:
        if filename.endswith(".csv"):
            yield from csv.DictReader(file)
        else:
            for line in file:
                yield json.loads(line)


keys = {}
failures = []
total_records = 0

print("DATAMIND AI - DATA VALIDATION")
print("=" * 50)

# Validate counts and primary keys
for filename, (expected, pk) in datasets.items():

    if not (RAW / filename).exists():
        failures.append(f"Missing file: {filename}")
        continue

    seen = set()
    count = duplicates = missing = 0

    for row in read_records(filename):
        count += 1
        value = row.get(pk)

        if not value or not str(value).strip():
            missing += 1
        elif value in seen:
            duplicates += 1
        else:
            seen.add(value)

    keys[filename] = seen
    total_records += count

    passed = (
        count == expected
        and duplicates == 0
        and missing == 0
    )

    status = "PASS" if passed else "FAIL"

    print(f"{filename}: {count:,} records - {status}")
    print(f"  Duplicates: {duplicates}, Missing IDs: {missing}")

    if not passed:
        failures.append(filename)

# Validate foreign keys
relationships = [
    ("transactions.csv", "customer_id", "customers.csv"),
    ("transactions.csv", "product_id", "products.csv"),
    ("campaign_responses.csv", "customer_id", "customers.csv"),
    ("campaign_responses.csv", "campaign_id", "campaigns.csv"),
    ("feedback.jsonl", "customer_id", "customers.csv"),
    ("customer_activity.jsonl", "customer_id", "customers.csv")
]

print("\nREFERENTIAL INTEGRITY")
print("=" * 50)

for child, fk, parent in relationships:

    if child not in keys or parent not in keys:
        failures.append(f"Cannot validate {child} -> {parent}")
        continue

    orphans = sum(
        row.get(fk) not in keys[parent]
        for row in read_records(child)
    )

    print(f"{child} -> {parent}: {orphans} orphans")

    if orphans:
        failures.append(f"{child}: Invalid {fk}")

print(f"\nTotal records: {total_records:,}")

if failures:
    print("VALIDATION FAILED")
    for failure in failures:
        print(failure)
    raise SystemExit(1)

print("ALL VALIDATIONS PASSED")
