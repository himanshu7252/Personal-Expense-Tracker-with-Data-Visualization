from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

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


sns.set_theme(style="whitegrid", context="talk")


def apply_page_styles() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(56, 189, 248, 0.18), transparent 24%),
                radial-gradient(circle at top right, rgba(14, 165, 233, 0.12), transparent 22%),
                linear-gradient(135deg, #07111f 0%, #0f172a 52%, #111827 100%);
            color: #e5eef7;
        }

        header[data-testid="stHeader"],
        div[data-testid="stToolbar"],
        footer,
        #MainMenu {
            visibility: hidden;
            height: 0;
        }

        section[data-testid="stSidebar"] {
            background: rgba(2, 6, 23, 0.88);
            border-right: 1px solid rgba(148, 163, 184, 0.18);
            color: #e5eef7;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label {
            color: #e5eef7;
        }

        section[data-testid="stSidebar"] button,
        section[data-testid="stSidebar"] input,
        section[data-testid="stSidebar"] textarea {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            caret-color: #ffffff;
        }

        section[data-testid="stSidebar"] [data-baseweb="base-input"],
        section[data-testid="stSidebar"] [data-baseweb="input"],
        section[data-testid="stSidebar"] .stDateInput input,
        section[data-testid="stSidebar"] .stNumberInput input {
            background-color: rgba(15, 23, 42, 0.95) !important;
            border-color: rgba(148, 163, 184, 0.26) !important;
        }

        section[data-testid="stSidebar"] button p,
        section[data-testid="stSidebar"] [role="button"] p {
            color: #0f172a !important;
        }

        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
        }

        .hero-card {
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.92), rgba(30, 41, 59, 0.78));
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 28px;
            padding: 1.6rem 1.8rem;
            box-shadow: 0 24px 80px rgba(2, 6, 23, 0.38);
            margin-bottom: 1.25rem;
        }

        .eyebrow {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            background: rgba(56, 189, 248, 0.14);
            color: #7dd3fc;
            font-size: 0.78rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 0.85rem;
        }

        .hero-card h1 {
            color: #f8fafc;
            font-size: 2.6rem;
            line-height: 1.05;
            margin: 0 0 0.6rem 0;
            font-weight: 800;
        }

        .hero-card p {
            color: #cbd5e1;
            margin-bottom: 0.35rem;
            max-width: 70ch;
        }

        .panel {
            background: rgba(15, 23, 42, 0.78);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 22px;
            padding: 1rem 1.1rem;
            box-shadow: 0 16px 60px rgba(2, 6, 23, 0.24);
        }

        .soft-note {
            color: #94a3b8;
            font-size: 0.92rem;
        }

        [data-testid="stMetric"] {
            background: rgba(15, 23, 42, 0.76);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 12px 40px rgba(2, 6, 23, 0.18);
        }

        [data-testid="stMetricValue"] {
            color: #f8fafc;
            font-weight: 800;
        }

        [data-testid="stMetricLabel"] {
            color: #94a3b8;
            font-size: 0.9rem;
        }

        div[data-testid="stDataFrame"] {
            background: rgba(15, 23, 42, 0.72);
            border-radius: 18px;
            padding: 0.35rem;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 0.45rem;
        }

        .stTabs [data-baseweb="tab"] {
            background: rgba(15, 23, 42, 0.62);
            border-radius: 999px;
            padding: 0.55rem 1rem;
            color: #cbd5e1;
            border: 1px solid rgba(148, 163, 184, 0.14);
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #0ea5e9, #38bdf8);
            color: #ffffff;
            border: 1px solid rgba(125, 211, 252, 0.35);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def format_money(value: float) -> str:
    return f"Rs. {value:,.0f}"


@st.cache_data(show_spinner=False)
def load_dashboard_data(csv_path: str) -> pd.DataFrame:
    path = Path(csv_path)
    if not path.exists():
        generate_synthetic_expense_data(output_csv=path, num_records=320)

    raw_df = load_expense_data(path)
    return clean_expense_data(raw_df)


def filter_expenses(
    df: pd.DataFrame,
    start_date,
    end_date,
    categories: list[str],
    payment_methods: list[str],
) -> pd.DataFrame:
    filtered = df.copy()
    filtered = filtered[
        (filtered["date"].dt.date >= start_date)
        & (filtered["date"].dt.date <= end_date)
    ]

    if categories:
        filtered = filtered[filtered["category"].isin(categories)]

    if payment_methods:
        filtered = filtered[filtered["payment_method"].isin(payment_methods)]

    return filtered.reset_index(drop=True)


def build_analysis(df: pd.DataFrame, monthly_income: float) -> dict[str, object]:
    category_df = category_wise_spending(df) if not df.empty else pd.DataFrame(columns=["category", "amount"])
    monthly_df = monthly_spending(df) if not df.empty else pd.DataFrame(columns=["month", "amount"])
    payment_df = payment_method_spending(df) if not df.empty else pd.DataFrame(columns=["payment_method", "amount"])
    daily_df = daily_spending(df) if not df.empty else pd.DataFrame(columns=["date", "amount"])

    top_category = highest_spending_category(category_df) if not category_df.empty else ("N/A", 0.0)
    avg_daily = average_daily_spending(df) if not df.empty else 0.0
    insights = savings_summary(df, monthly_income=monthly_income) if not df.empty else {
        "months_covered": 0,
        "assumed_monthly_income": monthly_income,
        "total_income": 0.0,
        "total_spending": 0.0,
        "estimated_savings": 0.0,
        "savings_rate_percent": 0.0,
        "average_monthly_spending": 0.0,
    }

    return {
        "category_df": category_df,
        "monthly_df": monthly_df,
        "payment_df": payment_df,
        "daily_df": daily_df,
        "top_category": top_category,
        "avg_daily": avg_daily,
        "insights": insights,
    }


def save_current_outputs(
    category_df: pd.DataFrame,
    monthly_df: pd.DataFrame,
    payment_df: pd.DataFrame,
    daily_df: pd.DataFrame,
    insights: dict,
    top_category: tuple[str, float],
    avg_daily: float,
) -> None:
    save_analysis_tables(category_df, monthly_df, payment_df, daily_df, OUTPUT_DIR)
    save_text_report(REPORT_DIR / "final_summary_report.txt", insights, top_category, avg_daily)
    plot_category_bar(category_df, CHART_DIR / "category_wise_bar_chart.png")
    plot_monthly_line(monthly_df, CHART_DIR / "monthly_spending_line_chart.png")
    plot_payment_pie(payment_df, CHART_DIR / "payment_method_pie_chart.png")
    plot_daily_trend(daily_df, CHART_DIR / "daily_spending_trend_chart.png")


def category_chart(category_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 6))
    if category_df.empty:
        ax.text(0.5, 0.5, "No category data available", ha="center", va="center")
        ax.axis("off")
        return fig

    plot_df = category_df.sort_values("amount", ascending=True)
    palette = sns.color_palette("crest", n_colors=len(plot_df))
    sns.barplot(
        data=plot_df,
        x="amount",
        y="category",
        hue="category",
        dodge=False,
        legend=False,
        palette=palette,
        ax=ax,
    )
    ax.set_title("Category-wise Spending", color="#e2e8f0", pad=16, weight="bold")
    ax.set_xlabel("Amount", color="#cbd5e1")
    ax.set_ylabel("")
    ax.set_facecolor("#0f172a")
    fig.patch.set_facecolor("#0f172a")
    ax.tick_params(colors="#cbd5e1")
    sns.despine(ax=ax, left=True, bottom=True)
    return fig


def monthly_chart(monthly_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 6))
    if monthly_df.empty:
        ax.text(0.5, 0.5, "No monthly data available", ha="center", va="center")
        ax.axis("off")
        return fig

    plot_df = monthly_df.copy()
    plot_df["month"] = pd.to_datetime(plot_df["month"], format="%Y-%m")
    plot_df = plot_df.sort_values("month")
    sns.lineplot(data=plot_df, x="month", y="amount", marker="o", linewidth=3, ax=ax, color="#38bdf8")
    ax.fill_between(plot_df["month"], plot_df["amount"], color="#38bdf8", alpha=0.12)
    ax.set_title("Monthly Spending Trend", color="#e2e8f0", pad=16, weight="bold")
    ax.set_xlabel("Month", color="#cbd5e1")
    ax.set_ylabel("Amount", color="#cbd5e1")
    ax.set_facecolor("#0f172a")
    fig.patch.set_facecolor("#0f172a")
    ax.tick_params(colors="#cbd5e1")
    fig.autofmt_xdate()
    sns.despine(ax=ax)
    return fig


def payment_chart(payment_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(8, 8))
    if payment_df.empty:
        ax.text(0.5, 0.5, "No payment data available", ha="center", va="center")
        ax.axis("off")
        return fig

    palette = sns.color_palette("viridis", n_colors=len(payment_df))
    ax.pie(
        payment_df["amount"],
        labels=payment_df["payment_method"],
        autopct="%1.1f%%",
        pctdistance=0.68,
        labeldistance=1.12,
        startangle=90,
        colors=palette,
        wedgeprops={"width": 0.42, "edgecolor": "#0f172a"},
        textprops={"color": "#ffffff", "weight": "bold", "fontsize": 11},
    )
    centre_circle = plt.Circle((0, 0), 0.58, fc="#0f172a")
    ax.add_artist(centre_circle)
    ax.set_title("Payment Method Distribution", color="#e2e8f0", pad=18, weight="bold")
    fig.patch.set_facecolor("#0f172a")
    ax.set_facecolor("#0f172a")
    return fig


def daily_chart(daily_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(12, 5))
    if daily_df.empty:
        ax.text(0.5, 0.5, "No daily data available", ha="center", va="center")
        ax.axis("off")
        return fig

    sns.lineplot(data=daily_df, x="date", y="amount", ax=ax, color="#f59e0b", linewidth=2.5)
    ax.set_title("Daily Spending Trend", color="#e2e8f0", pad=16, weight="bold")
    ax.set_xlabel("Date", color="#cbd5e1")
    ax.set_ylabel("Amount", color="#cbd5e1")
    ax.set_facecolor("#0f172a")
    fig.patch.set_facecolor("#0f172a")
    ax.tick_params(colors="#cbd5e1")
    fig.autofmt_xdate(rotation=40)
    sns.despine(ax=ax)
    return fig


def render_stat(value: str, label: str, help_text: str) -> None:
    st.metric(label=label, value=value, help=help_text)


def main() -> None:
    st.set_page_config(
        page_title="Expense Pulse Dashboard",
        page_icon="chart_with_upwards_trend",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    apply_page_styles()

    st.sidebar.title("Expense Pulse")
    st.sidebar.caption("Modern finance dashboard for the expense tracker project.")
    st.sidebar.divider()

    if st.sidebar.button("Refresh demo data", use_container_width=True):
        generate_synthetic_expense_data(output_csv=DATA_CSV, num_records=320)
        load_dashboard_data.clear()
        st.rerun()

    full_df = load_dashboard_data(str(DATA_CSV))

    st.sidebar.subheader("Filters")
    min_date = full_df["date"].min().date()
    max_date = full_df["date"].max().date()
    date_range = st.sidebar.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    if isinstance(date_range, tuple):
        start_date, end_date = date_range
    else:
        start_date = end_date = date_range

    category_options = sorted(full_df["category"].unique().tolist())
    payment_options = sorted(full_df["payment_method"].unique().tolist())
    selected_categories = st.sidebar.multiselect(
        "Categories",
        options=category_options,
        default=category_options,
    )
    selected_payments = st.sidebar.multiselect(
        "Payment methods",
        options=payment_options,
        default=payment_options,
    )
    monthly_income = st.sidebar.number_input(
        "Monthly income assumption",
        min_value=1000.0,
        max_value=500000.0,
        value=50000.0,
        step=1000.0,
    )

    filtered_df = filter_expenses(
        full_df,
        start_date=start_date,
        end_date=end_date,
        categories=selected_categories,
        payment_methods=selected_payments,
    )
    analysis = build_analysis(filtered_df, monthly_income=monthly_income)

    insights = analysis["insights"]
    top_category = analysis["top_category"]
    avg_daily = analysis["avg_daily"]
    category_df = analysis["category_df"]
    monthly_df = analysis["monthly_df"]
    payment_df = analysis["payment_df"]
    daily_df = analysis["daily_df"]

    hero_col1, hero_col2 = st.columns([3, 1])
    with hero_col1:
        st.markdown(
            """
            <div class="hero-card">
                <div class="eyebrow">Personal Expense Dashboard</div>
                <h1>See where money goes, at a glance.</h1>
                <p>
                    A polished analytics frontend for your expense tracker. Explore spending trends,
                    payment patterns, and savings insights without leaving the browser.
                </p>
                <p class="soft-note">Live filters update every chart and summary card on the page.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with hero_col2:
        st.markdown(
            f"""
            <div class="panel">
                <div class="soft-note">Records in view</div>
                <h2 style="margin: 0.2rem 0 0.8rem 0; color: #f8fafc;">{len(filtered_df)}</h2>
                <div class="soft-note">Date window</div>
                <div style="color: #e2e8f0; font-weight: 700;">{start_date} to {end_date}</div>
                <div style="height: 0.7rem;"></div>
                <div class="soft-note">Top category</div>
                <div style="color: #e2e8f0; font-weight: 700;">{top_category[0]}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if filtered_df.empty:
        st.warning("No records match the current filters. Expand the date range or reset the sidebar selections.")
        return

    st.markdown("### Key Metrics")
    metric_cols = st.columns(4)
    with metric_cols[0]:
        render_stat(format_money(insights["total_spending"]), "Total Spending", "Sum of all selected expenses")
    with metric_cols[1]:
        render_stat(format_money(insights["estimated_savings"]), "Estimated Savings", "Income assumption minus selected spending")
    with metric_cols[2]:
        render_stat(format_money(avg_daily), "Average Daily Spend", "Mean of the daily spending trend")
    with metric_cols[3]:
        render_stat(top_category[0], "Top Category", f"{format_money(top_category[1])} spent in the leading category")

    tab_overview, tab_breakdown, tab_data, tab_export = st.tabs(["Overview", "Breakdown", "Data", "Export"])

    with tab_overview:
        left_col, right_col = st.columns([1.1, 0.9], gap="large")
        with left_col:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.pyplot(category_chart(category_df), use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with right_col:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.pyplot(payment_chart(payment_df), use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.pyplot(monthly_chart(monthly_df), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_breakdown:
        col_left, col_right = st.columns(2, gap="large")
        with col_left:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.pyplot(daily_chart(daily_df), use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        with col_right:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.subheader("Financial Snapshot")
            st.write(
                f"Months covered: {int(insights['months_covered'])} | "
                f"Savings rate: {insights['savings_rate_percent']:.1f}% | "
                f"Average monthly spending: {format_money(insights['average_monthly_spending'])}"
            )
            st.dataframe(category_df, use_container_width=True, hide_index=True)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Monthly summary")
        st.dataframe(monthly_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_data:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Filtered expense records")
        st.dataframe(filtered_df, use_container_width=True, height=420, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_export:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Export current analysis")
        st.write(
            "Save the current filtered view to the existing project outputs. This keeps the frontend and the original report artifacts in sync."
        )

        if st.button("Export tables, charts, and report", type="primary"):
            save_current_outputs(
                category_df=category_df,
                monthly_df=monthly_df,
                payment_df=payment_df,
                daily_df=daily_df,
                insights=insights,
                top_category=top_category,
                avg_daily=avg_daily,
            )
            st.success(f"Exports saved to {OUTPUT_DIR} and {REPORT_DIR}.")

        st.download_button(
            "Download filtered data as CSV",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="filtered_expenses.csv",
            mime="text/csv",
            use_container_width=True,
        )
        st.download_button(
            "Download category summary CSV",
            data=category_df.to_csv(index=False).encode("utf-8"),
            file_name="category_summary.csv",
            mime="text/csv",
            use_container_width=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()