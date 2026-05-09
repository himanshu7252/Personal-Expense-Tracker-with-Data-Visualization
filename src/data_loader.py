from __future__ import annotations

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = ["date", "category", "amount", "payment_method", "note"]


def load_expense_data(csv_path: Path) -> pd.DataFrame:
    """Load raw expense CSV file."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Expense data file not found: {csv_path}")

    df = pd.read_csv(csv_path)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return df


def clean_expense_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize expense data for analysis."""
    clean_df = df.copy()

    clean_df.columns = [col.strip().lower() for col in clean_df.columns]

    clean_df["date"] = pd.to_datetime(clean_df["date"], errors="coerce")
    clean_df["amount"] = pd.to_numeric(clean_df["amount"], errors="coerce")

    clean_df["category"] = clean_df["category"].astype(str).str.strip().str.title()
    clean_df["payment_method"] = (
        clean_df["payment_method"].astype(str).str.strip().str.title()
    )
    clean_df["note"] = clean_df["note"].fillna("No note").astype(str).str.strip()

    clean_df = clean_df.dropna(subset=["date", "amount", "category", "payment_method"])
    clean_df = clean_df[clean_df["amount"] > 0]

    return clean_df.sort_values("date").reset_index(drop=True)
