from __future__ import annotations

from pathlib import Path
import random

import numpy as np
import pandas as pd


CATEGORIES = [
    "Food",
    "Transport",
    "Rent",
    "Utilities",
    "Shopping",
    "Healthcare",
    "Entertainment",
    "Education",
    "Subscriptions",
    "Travel",
    "Miscellaneous",
]

PAYMENT_METHODS = ["Cash", "UPI", "Credit Card", "Debit Card", "Net Banking"]

NOTES = {
    "Food": ["Lunch", "Groceries", "Cafe", "Snacks"],
    "Transport": ["Cab fare", "Fuel", "Metro card", "Bus pass"],
    "Rent": ["Monthly rent"],
    "Utilities": ["Electricity bill", "Water bill", "Internet bill"],
    "Shopping": ["Clothes", "Electronics", "Household items"],
    "Healthcare": ["Medicines", "Doctor visit", "Health checkup"],
    "Entertainment": ["Movie tickets", "Streaming", "Weekend outing"],
    "Education": ["Course fee", "Books", "Certification"],
    "Subscriptions": ["Music app", "Software tool", "Cloud storage"],
    "Travel": ["Flight booking", "Hotel", "Local commute"],
    "Miscellaneous": ["Gifts", "Unexpected expense", "Other"],
}


def generate_synthetic_expense_data(
    output_csv: Path,
    num_records: int = 300,
    start_date: str = "2025-01-01",
    end_date: str = "2025-12-31",
    seed: int = 42,
) -> pd.DataFrame:
    """Generate a realistic synthetic expense dataset and store it as CSV."""
    random.seed(seed)
    rng = np.random.default_rng(seed)

    date_range = pd.date_range(start=start_date, end=end_date, freq="D")

    records = []
    for _ in range(num_records):
        category = random.choice(CATEGORIES)
        payment_method = random.choice(PAYMENT_METHODS)
        date = random.choice(date_range)

        base_amount = {
            "Food": rng.normal(350, 120),
            "Transport": rng.normal(220, 90),
            "Rent": rng.normal(12000, 400),
            "Utilities": rng.normal(2000, 500),
            "Shopping": rng.normal(1500, 700),
            "Healthcare": rng.normal(900, 300),
            "Entertainment": rng.normal(700, 250),
            "Education": rng.normal(2500, 1000),
            "Subscriptions": rng.normal(450, 120),
            "Travel": rng.normal(3500, 1500),
            "Miscellaneous": rng.normal(600, 200),
        }[category]

        amount = max(50, round(float(base_amount), 2))

        records.append(
            {
                "date": date.strftime("%Y-%m-%d"),
                "category": category,
                "amount": amount,
                "payment_method": payment_method,
                "note": random.choice(NOTES[category]),
            }
        )

    df = pd.DataFrame(records).sort_values("date").reset_index(drop=True)

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    return df
