import csv
import random
from pathlib import Path
from faker import Faker

fake = Faker("en_IN")

Faker.seed(42)
random.seed(42)

NUM_CUSTOMERS = 10000

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = ROOT / "data/raw/customers.csv"

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

customers = []

for i in range(1, NUM_CUSTOMERS + 1):

    signup_date = fake.date_between(
        start_date="-5y",
        end_date="today"
    )

    customer = {
        "customer_id": f"CUST{i:06d}",
        "customer_name": fake.name(),
        "age": random.randint(18, 75),
        "city": fake.city(),
        "signup_date": signup_date,
        "membership_type": random.choices(
            ["Basic", "Silver", "Gold", "Premium"],
            weights=[50, 25, 15, 10]
        )[0],
        "updated_at": fake.date_between(
            start_date=signup_date,
            end_date="today"
        )
    }

    customers.append(customer)

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=customers[0].keys()
    )

    writer.writeheader()
    writer.writerows(customers)

print(f"Generated {len(customers)} customer records.")
print(f"File saved at: {OUTPUT_PATH}")
