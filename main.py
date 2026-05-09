from __future__ import annotations

from pathlib import Path

from src.analyzer import (
    average_daily_spending,
    category_wise_spending,
    daily_spending,
    highest_spending_category,
    monthly_spending,
    payment_method_spending,
    savings_summary,
)
from src.data_generator import generate_synthetic_expense_data
from src.data_loader import clean_expense_data, load_expense_data
from src.reporter import save_analysis_tables, save_text_report
from src.visualizer import (
    plot_category_bar,
    plot_daily_trend,
    plot_monthly_line,
    plot_payment_pie,
)


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_CSV = PROJECT_ROOT / "data" / "expenses.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
REPORT_DIR = PROJECT_ROOT / "reports"


def run_pipeline() -> None:
    print("Step 1/8: Preparing dataset...")
    if not DATA_CSV.exists():
        generate_synthetic_expense_data(output_csv=DATA_CSV, num_records=320)
        print(f"Synthetic dataset created at: {DATA_CSV}")
    else:
        print(f"Using existing dataset: {DATA_CSV}")

    print("Step 2/8: Loading and cleaning expense data...")
    raw_df = load_expense_data(DATA_CSV)
    clean_df = clean_expense_data(raw_df)

    print("Step 3/8: Running category-wise analysis...")
    category_df = category_wise_spending(clean_df)

    print("Step 4/8: Running monthly trend analysis...")
    monthly_df = monthly_spending(clean_df)

    print("Step 5/8: Running payment method analysis...")
    payment_df = payment_method_spending(clean_df)
    daily_df = daily_spending(clean_df)

    print("Step 6/8: Calculating key financial insights...")
    top_category = highest_spending_category(category_df)
    avg_daily = average_daily_spending(clean_df)
    insights = savings_summary(clean_df, monthly_income=50000)

    print("Step 7/8: Generating visualizations...")
    plot_category_bar(category_df, CHART_DIR / "category_wise_bar_chart.png")
    plot_monthly_line(monthly_df, CHART_DIR / "monthly_spending_line_chart.png")
    plot_payment_pie(payment_df, CHART_DIR / "payment_method_pie_chart.png")
    plot_daily_trend(daily_df, CHART_DIR / "daily_spending_trend_chart.png")

    print("Step 8/8: Saving reports...")
    save_analysis_tables(category_df, monthly_df, payment_df, daily_df, OUTPUT_DIR)
    save_text_report(REPORT_DIR / "final_summary_report.txt", insights, top_category, avg_daily)

    print("\nAnalysis completed successfully.")
    print(f"Top spending category: {top_category[0]} ({top_category[1]:.2f})")
    print(f"Average daily spending: {avg_daily:.2f}")
    print(f"Total spending: {insights['total_spending']:.2f}")
    print(f"Estimated savings: {insights['estimated_savings']:.2f}")
    print(f"Charts saved in: {CHART_DIR}")
    print(f"Text report saved at: {REPORT_DIR / 'final_summary_report.txt'}")


if __name__ == "__main__":
    run_pipeline()
