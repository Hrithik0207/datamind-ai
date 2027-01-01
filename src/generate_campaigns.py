import csv
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(43)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

END_DATE = date(2026, 12, 31)

with open(RAW / "customers.csv", encoding="utf-8") as file:
    customers = list(csv.DictReader(file))

campaigns = []

# Generate 100 campaigns
for i in range(1, 101):

    start = END_DATE - timedelta(
        days=random.randint(30, 365)
    )

    campaign = {
        "campaign_id": f"CAMP{i:04d}",
        "campaign_name": f"Campaign {i}",
        "campaign_type": random.choice(
            ["Discount", "Retention", "Product Launch", "Loyalty"]
        ),
        "start_date": start,
        "end_date": min(
            start + timedelta(days=random.randint(7, 30)),
            END_DATE
        ),
        "budget": random.randint(10000, 100000),
        "channel": random.choice(
            ["Email", "SMS", "Social Media", "Push Notification"]
        )
    }

    campaigns.append(campaign)

with open(RAW / "campaigns.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file, fieldnames=campaigns[0].keys()
    )

    writer.writeheader()
    writer.writerows(campaigns)

# Generate campaign responses
columns = [
    "response_id", "campaign_id", "customer_id",
    "response_date", "response_type", "conversion_status"
]

# Only include customers who joined before campaign ended
eligible = {
    c["campaign_id"]: [
        customer for customer in customers
        if date.fromisoformat(customer["signup_date"])
        <= c["end_date"]
    ]
    for c in campaigns
}

with open(RAW / "campaign_responses.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for i in range(1, 50001):

        campaign = random.choice(campaigns)
        customer = random.choice(
            eligible[campaign["campaign_id"]]
        )

        start = max(
            campaign["start_date"],
            date.fromisoformat(customer["signup_date"])
        )

        response_date = start + timedelta(
            days=random.randint(
                0, (campaign["end_date"] - start).days
            )
        )

        response = random.choices(
            ["Ignored", "Opened", "Clicked", "Purchased"],
            weights=[50, 25, 15, 10]
        )[0]

        writer.writerow({
            "response_id": f"RESP{i:08d}",
            "campaign_id": campaign["campaign_id"],
            "customer_id": customer["customer_id"],
            "response_date": response_date,
            "response_type": response,
            "conversion_status": int(response == "Purchased")
        })

print("Generated 100 campaigns.")
print("Generated 50000 campaign responses.")
