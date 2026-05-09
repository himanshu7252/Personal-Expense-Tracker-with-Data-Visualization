from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


sns.set_theme(style="whitegrid")


def _save_plot(fig: plt.Figure, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_category_bar(category_df: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=category_df,
        x="category",
        y="amount",
        hue="category",
        legend=False,
        ax=ax,
        palette="viridis",
    )
    ax.set_title("Category-wise Spending")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=30)
    _save_plot(fig, output_path)


def plot_monthly_line(monthly_df: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.lineplot(data=monthly_df, x="month", y="amount", marker="o", ax=ax, color="#2E86AB")
    ax.set_title("Monthly Spending Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=45)
    _save_plot(fig, output_path)


def plot_payment_pie(payment_df: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(
        payment_df["amount"],
        labels=payment_df["payment_method"],
        autopct="%1.1f%%",
        startangle=90,
    )
    ax.set_title("Payment Method Distribution")
    _save_plot(fig, output_path)


def plot_daily_trend(daily_df: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.lineplot(data=daily_df, x="date", y="amount", ax=ax, color="#F18F01")
    ax.set_title("Daily Spending Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=45)
    _save_plot(fig, output_path)
