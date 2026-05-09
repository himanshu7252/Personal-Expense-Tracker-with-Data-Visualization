from __future__ import annotations

import pandas as pd


def category_wise_spending(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )


def monthly_spending(df: pd.DataFrame) -> pd.DataFrame:
    monthly_df = df.copy()
    monthly_df["month"] = monthly_df["date"].dt.to_period("M").astype(str)
    return (
        monthly_df.groupby("month", as_index=False)["amount"]
        .sum()
        .sort_values("month")
    )


def payment_method_spending(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("payment_method", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )


def daily_spending(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("date", as_index=False)["amount"]
        .sum()
        .sort_values("date")
    )


def highest_spending_category(category_df: pd.DataFrame) -> tuple[str, float]:
    top_row = category_df.iloc[0]
    return str(top_row["category"]), float(top_row["amount"])


def average_daily_spending(df: pd.DataFrame) -> float:
    daily_df = daily_spending(df)
    return float(daily_df["amount"].mean()) if not daily_df.empty else 0.0


def savings_summary(df: pd.DataFrame, monthly_income: float = 50000.0) -> dict:
    total_spending = float(df["amount"].sum())
    month_count = max(1, int(df["date"].dt.to_period("M").nunique()))

    total_income = monthly_income * month_count
    estimated_savings = total_income - total_spending
    savings_rate = (estimated_savings / total_income) * 100 if total_income > 0 else 0.0

    return {
        "months_covered": month_count,
        "assumed_monthly_income": monthly_income,
        "total_income": total_income,
        "total_spending": total_spending,
        "estimated_savings": estimated_savings,
        "savings_rate_percent": savings_rate,
        "average_monthly_spending": total_spending / month_count,
    }
