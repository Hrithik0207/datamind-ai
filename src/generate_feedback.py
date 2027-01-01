import csv
import json
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(44)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

END_DATE = date(2026, 12, 31)

with open(RAW / "customers.csv", encoding="utf-8") as file:
    customers = [
        row for row in csv.DictReader(file)
        if date.fromisoformat(row["signup_date"]) <= END_DATE
    ]

feedback_templates = {
    1: [
        "Very poor customer service.",
        "My complaint has not been resolved."
    ],
    2: [
        "Delivery was delayed.",
        "Product quality needs improvement."
    ],
    3: [
        "Average experience.",
        "Service could be better."
    ],
    4: [
        "Good product and service.",
        "Satisfied with my purchase."
    ],
    5: [
        "Excellent customer experience.",
        "Very happy with the service."
    ]
}

with open(RAW / "feedback.jsonl", "w",
          encoding="utf-8") as file:

    for i in range(1, 10001):

        customer = random.choice(customers)

        rating = random.choices(
            [1, 2, 3, 4, 5],
            weights=[10, 15, 20, 30, 25]
        )[0]

        signup = date.fromisoformat(customer["signup_date"])

        start = max(
            signup,
            END_DATE - timedelta(days=365)
        )

        feedback_date = start + timedelta(
            days=random.randint(0, (END_DATE - start).days)
        )

        if rating <= 2:
            status = random.choice(
                ["Open", "Resolved", "In Progress"]
            )
        else:
            status = "Not Applicable"

        feedback = {
            "feedback_id": f"FDBK{i:07d}",
            "customer_id": customer["customer_id"],
            "feedback_date": feedback_date.isoformat(),
            "rating": rating,
            "feedback_text": random.choice(
                feedback_templates[rating]
            ),
            "complaint_status": status
        }

        file.write(json.dumps(feedback) + "\n")

print("Generated 10000 customer feedback records.")
print(f"File saved at: {RAW / 'feedback.jsonl'}")
