"""Summary tables for the Ethiopia job market dataset."""

from __future__ import annotations

import pandas as pd

from .text_processing import add_text_features, skill_frequency


def top_values(df: pd.DataFrame, column: str, n: int = 10) -> pd.DataFrame:
    """Return the most frequent values in a column."""
    if column not in df.columns:
        return pd.DataFrame(columns=[column, "count"])

    return (
        df[column]
        .dropna()
        .value_counts()
        .head(n)
        .rename_axis(column)
        .reset_index(name="count")
    )


def monthly_posting_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Return job-posting counts by posted month."""
    if "posted_date" not in df.columns:
        return pd.DataFrame(columns=["posted_month", "count"])

    dated = df.dropna(subset=["posted_date"]).copy()
    if dated.empty:
        return pd.DataFrame(columns=["posted_month", "count"])

    dated["posted_month"] = dated["posted_date"].dt.to_period("M").astype(str)
    return dated.groupby("posted_month", as_index=False).size().rename(columns={"size": "count"})


def build_summary_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Build the core summary tables used in the report."""
    enriched = add_text_features(df)
    return {
        "top_locations": top_values(df, "location"),
        "top_companies": top_values(df, "company"),
        "top_categories": top_values(df, "category"),
        "job_types": top_values(df, "job_type"),
        "experience_levels": top_values(df, "experience_level"),
        "monthly_posting_trend": monthly_posting_trend(df),
        "skill_frequency": skill_frequency(enriched),
    }
