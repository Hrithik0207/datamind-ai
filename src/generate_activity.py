import csv
import json
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(45)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

END_DATE = date(2026, 12, 31)

with open(RAW / "customers.csv", encoding="utf-8") as file:
    customers = [
        row for row in csv.DictReader(file)
        if date.fromisoformat(row["signup_date"]) <= END_DATE
    ]

activity_types = [
    "Login",
    "Product View",
    "Add to Cart",
    "Checkout",
    "Search",
    "Logout"
]

with open(RAW / "customer_activity.jsonl", "w",
          encoding="utf-8") as file:

    for i in range(1, 100001):

        customer = random.choice(customers)

        signup = date.fromisoformat(
            customer["signup_date"]
        )

        start = max(
            signup,
            END_DATE - timedelta(days=365)
        )

        activity_date = start + timedelta(
            days=random.randint(
                0, (END_DATE - start).days
            )
        )

        activity = {
            "activity_id": f"ACT{i:08d}",
            "customer_id": customer["customer_id"],
            "activity_date": activity_date.isoformat(),
            "activity_type": random.choices(
                activity_types,
                weights=[25, 30, 15, 10, 15, 5]
            )[0],
            "session_duration": random.randint(10, 1800),
            "device_type": random.choices(
                ["Mobile", "Desktop", "Tablet"],
                weights=[65, 30, 5]
            )[0]
        }

        file.write(json.dumps(activity) + "\n")

print("Generated 100000 customer activity records.")
print(f"File saved at: {RAW / 'customer_activity.jsonl'}")
