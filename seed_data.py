"""
seed_data.py — Generate a realistic sample dataset for the pipeline.

Usage:
    python seed_data.py                  # writes to data/sales_raw.csv
    python seed_data.py --rows 500 --out data/sales_raw.csv
"""

import argparse
import os
import random
from datetime import date, timedelta

import pandas as pd

PRODUCTS = {
    "Laptop":    1200,
    "Phone":      800,
    "Tablet":     450,
    "Monitor":    350,
    "Keyboard":    75,
    "Mouse":       40,
    "Headphones": 150,
    "Webcam":      90,
    "USB Hub":     30,
    "SSD":        120,
}

START_DATE = date(2025, 1, 1)
NUM_CUSTOMERS = 80


def generate(n_rows: int, seed: int = 42) -> pd.DataFrame:
    random.seed(seed)
    products = list(PRODUCTS.keys())
    rows = []

    for order_id in range(1, n_rows + 1):
        product = random.choice(products)
        base_price = PRODUCTS[product]
        # Slight price variance ±5 %
        price = round(base_price * random.uniform(0.95, 1.05), 2)
        quantity = random.choices([1, 2, 3, 4, 5], weights=[50, 25, 12, 8, 5])[0]
        days_offset = random.randint(0, 364)
        order_date = START_DATE + timedelta(days=days_offset)

        rows.append(
            {
                "order_id": order_id,
                "customer_id": random.randint(1, NUM_CUSTOMERS),
                "product": product,
                "quantity": quantity,
                "price": price,
                "order_date": order_date.isoformat(),
            }
        )

    df = pd.DataFrame(rows).sort_values("order_date").reset_index(drop=True)
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed raw sales data.")
    parser.add_argument("--rows", type=int, default=300, help="Number of rows to generate (default: 300)")
    parser.add_argument("--out", default="data/sales_raw.csv", help="Output CSV path")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    df = generate(args.rows)
    df.to_csv(args.out, index=False)
    print(f"Generated {len(df)} rows → {args.out}")


if __name__ == "__main__":
    main()
