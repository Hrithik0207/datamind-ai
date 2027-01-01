import csv
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

NUM_TRANSACTIONS = 500000
END_DATE = date(2026, 12, 31)

# Load existing datasets
with open(RAW / "customers.csv", encoding="utf-8") as file:
    customers = list(csv.DictReader(file))

with open(RAW / "products.csv", encoding="utf-8") as file:
    products = list(csv.DictReader(file))

# Assign purchasing behavior
profiles = random.choices(
    ["Regular", "High Value", "Occasional", "Declining"],
    weights=[50, 20, 20, 10],
    k=len(customers)
)

weights = {
    "Regular": 5,
    "High Value": 10,
    "Occasional": 2,
    "Declining": 4
}

customer_weights = [weights[p] for p in profiles]

selected_customers = random.choices(
    range(len(customers)),
    weights=customer_weights,
    k=NUM_TRANSACTIONS
)

columns = [
    "transaction_id", "customer_id", "product_id",
    "transaction_date", "quantity", "unit_price",
    "total_amount", "payment_method",
    "transaction_status", "updated_at"
]

with open(RAW / "transactions.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for i, index in enumerate(selected_customers, 1):

        customer = customers[index]
        product = random.choice(products)
        profile = profiles[index]

        signup = date.fromisoformat(customer["signup_date"])

        start = max(signup, END_DATE - timedelta(days=730))
        end = END_DATE

        # Simulate declining customer engagement
        if profile == "Declining":
            end = max(start, END_DATE - timedelta(days=90))

        end = max(start, end)

        transaction_date = start + timedelta(
            days=random.randint(0, (end - start).days)
        )

        quantity = random.randint(
            1, 5 if profile == "High Value" else 3
        )

        price = int(product["price"])

        writer.writerow({
            "transaction_id": f"TXN{i:09d}",
            "customer_id": customer["customer_id"],
            "product_id": product["product_id"],
            "transaction_date": transaction_date,
            "quantity": quantity,
            "unit_price": price,
            "total_amount": quantity * price,
            "payment_method": random.choice(
                ["UPI", "Credit Card", "Debit Card", "Cash"]
            ),
            "transaction_status": random.choices(
                ["Completed", "Cancelled", "Refunded"],
                weights=[94, 4, 2]
            )[0],
            "updated_at": transaction_date
        })

print(f"Generated {NUM_TRANSACTIONS} transactions.")
print(f"File saved at: {RAW / 'transactions.csv'}")
