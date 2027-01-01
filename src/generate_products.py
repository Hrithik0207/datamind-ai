import csv
import random
from pathlib import Path

random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = ROOT / "data/raw/products.csv"

catalog = {
    "Electronics": [
        "Headphones", "Smartwatch", "Keyboard", "Speaker"
    ],
    "Clothing": [
        "Shirt", "Jeans", "Jacket", "T-Shirt"
    ],
    "Home": [
        "Lamp", "Chair", "Bedsheet", "Curtains"
    ],
    "Fitness": [
        "Yoga Mat", "Dumbbells", "Resistance Band", "Gym Bag"
    ],
    "Accessories": [
        "Wallet", "Backpack", "Sunglasses", "Watch"
    ]
}

products = []

for category, names in catalog.items():
    for name in names:
        products.append({
            "product_id": f"PROD{len(products) + 1:04d}",
            "product_name": name,
            "category": category,
            "price": random.randint(200, 10000)
        })

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file, fieldnames=products[0].keys()
    )
    writer.writeheader()
    writer.writerows(products)

print(f"Generated {len(products)} products.")
print(f"File saved at: {OUTPUT_PATH}")
