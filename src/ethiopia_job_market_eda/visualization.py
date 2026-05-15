"""Charting utilities for project reports."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from .config import FIGURES_DIR
from .eda import monthly_posting_trend, top_values
from .text_processing import add_text_features, skill_frequency

sns.set_theme(style="whitegrid", palette="Set2")


def _save_current_figure(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches="tight")
    plt.close()
    return path


def plot_top_values(df: pd.DataFrame, column: str, title: str, filename: str, n: int = 10) -> Path | None:
    """Create a horizontal bar chart for the most common values in a column."""
    table = top_values(df, column, n=n)
    if table.empty:
        return None

    plt.figure(figsize=(10, 6))
    sns.barplot(data=table, x="count", y=column, hue=column, legend=False)
    plt.title(title)
    plt.xlabel("Number of job postings")
    plt.ylabel("")
    return _save_current_figure(FIGURES_DIR / filename)


def plot_monthly_trend(df: pd.DataFrame, filename: str = "monthly_posting_trend.png") -> Path | None:
    """Create a line chart of postings over time."""
    table = monthly_posting_trend(df)
    if table.empty:
        return None

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=table, x="posted_month", y="count", marker="o")
    plt.title("Monthly Job Posting Trend")
    plt.xlabel("Posted month")
    plt.ylabel("Number of job postings")
    plt.xticks(rotation=45, ha="right")
    return _save_current_figure(FIGURES_DIR / filename)


def plot_skill_frequency(df: pd.DataFrame, filename: str = "skill_frequency.png", n: int = 15) -> Path | None:
    """Create a bar chart for regex-extracted skill frequency."""
    table = skill_frequency(add_text_features(df)).head(n)
    if table.empty:
        return None

    plt.figure(figsize=(10, 6))
    sns.barplot(data=table, x="count", y="skill", hue="skill", legend=False)
    plt.title("Most Frequent Skills in Job Descriptions")
    plt.xlabel("Number of mentions")
    plt.ylabel("")
    return _save_current_figure(FIGURES_DIR / filename)


def create_standard_figures(df: pd.DataFrame) -> list[Path]:
    """Create the standard figure set for the project report."""
    outputs = [
        plot_top_values(df, "location", "Top Job Locations", "top_locations.png"),
        plot_top_values(df, "company", "Top Hiring Companies", "top_companies.png"),
        plot_top_values(df, "category", "Top Job Categories", "top_categories.png"),
        plot_top_values(df, "experience_level", "Experience Level Demand", "experience_levels.png"),
        plot_monthly_trend(df),
        plot_skill_frequency(df),
    ]
    return [path for path in outputs if path is not None]
