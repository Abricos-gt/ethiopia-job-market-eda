"""Cleaning helpers for Ethiopia job-posting datasets."""

from __future__ import annotations

import re
from typing import Iterable

import pandas as pd

from .config import EXPECTED_COLUMNS

COLUMN_ALIASES = {
    "job_title": "title",
    "position": "title",
    "role": "title",
    "organization": "company",
    "employer": "company",
    "company_name": "company",
    "city": "location",
    "region": "location",
    "job_category": "category",
    "employment_type": "job_type",
    "type": "job_type",
    "level": "experience_level",
    "seniority": "experience_level",
    "date_posted": "posted_date",
    "posting_date": "posted_date",
    "closing_date": "deadline",
    "application_deadline": "deadline",
    "job_description": "description",
    "link": "url",
    "job_url": "url",
}


def normalize_column_name(column: str) -> str:
    """Convert a column name to snake_case."""
    column = column.strip().lower()
    column = re.sub(r"[^a-z0-9]+", "_", column)
    return column.strip("_")


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with consistent snake_case column names and known aliases."""
    cleaned = df.copy()
    normalized_columns = [normalize_column_name(col) for col in cleaned.columns]
    cleaned.columns = [COLUMN_ALIASES.get(col, col) for col in normalized_columns]
    return cleaned


def add_missing_columns(df: pd.DataFrame, columns: Iterable[str] = EXPECTED_COLUMNS) -> pd.DataFrame:
    """Add expected columns that are absent from the input data."""
    cleaned = df.copy()
    for column in columns:
        if column not in cleaned.columns:
            cleaned[column] = pd.NA
    return cleaned


def clean_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Trim whitespace and collapse repeated spaces in object columns."""
    cleaned = df.copy()
    object_columns = cleaned.select_dtypes(include=["object", "string"]).columns
    for column in object_columns:
        cleaned[column] = (
            cleaned[column]
            .astype("string")
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
            .replace("", pd.NA)
        )
    return cleaned


def parse_date_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Parse common posting date columns when they are available."""
    cleaned = df.copy()
    for column in ["posted_date", "deadline"]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_datetime(cleaned[column], errors="coerce")
    return cleaned


def remove_duplicate_jobs(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate postings using URL first, then title/company/location."""
    cleaned = df.copy()
    if "url" in cleaned.columns:
        cleaned = cleaned.drop_duplicates(subset=["url"], keep="first")

    key_columns = [col for col in ["title", "company", "location", "deadline"] if col in cleaned.columns]
    if key_columns:
        cleaned = cleaned.drop_duplicates(subset=key_columns, keep="first")
    return cleaned.reset_index(drop=True)


def clean_jobs(df: pd.DataFrame) -> pd.DataFrame:
    """Run the standard cleaning pipeline for job listing data."""
    cleaned = normalize_columns(df)
    cleaned = add_missing_columns(cleaned)
    cleaned = clean_text_columns(cleaned)
    cleaned = parse_date_columns(cleaned)
    cleaned = remove_duplicate_jobs(cleaned)
    return cleaned[EXPECTED_COLUMNS]
