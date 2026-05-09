from __future__ import annotations

from pathlib import Path

import pandas as pd


def save_analysis_tables(
    category_df: pd.DataFrame,
    monthly_df: pd.DataFrame,
    payment_df: pd.DataFrame,
    daily_df: pd.DataFrame,
    output_dir: Path,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    category_df.to_csv(output_dir / "category_summary.csv", index=False)
    monthly_df.to_csv(output_dir / "monthly_summary.csv", index=False)
    payment_df.to_csv(output_dir / "payment_summary.csv", index=False)
    daily_df.to_csv(output_dir / "daily_summary.csv", index=False)


def save_text_report(
    report_path: Path,
    insights: dict,
    top_category: tuple[str, float],
    avg_daily_spending: float,
) -> None:
    report_path.parent.mkdir(parents=True, exist_ok=True)

    category_name, category_amount = top_category

    lines = [
        "PERSONAL EXPENSE TRACKER REPORT",
        "=" * 40,
        f"Months covered: {insights['months_covered']}",
        f"Assumed monthly income: {insights['assumed_monthly_income']:.2f}",
        f"Total income (estimated): {insights['total_income']:.2f}",
        f"Total spending: {insights['total_spending']:.2f}",
        f"Estimated savings: {insights['estimated_savings']:.2f}",
        f"Savings rate: {insights['savings_rate_percent']:.2f}%",
        f"Average monthly spending: {insights['average_monthly_spending']:.2f}",
        f"Average daily spending: {avg_daily_spending:.2f}",
        f"Highest spending category: {category_name} ({category_amount:.2f})",
    ]

    report_path.write_text("\n".join(lines), encoding="utf-8")
