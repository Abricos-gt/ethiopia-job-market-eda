"""Shared paths and expected data schema."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

RAW_JOBS_FILE = RAW_DATA_DIR / "ethiopia_jobs_raw.csv"
CLEAN_JOBS_FILE = PROCESSED_DATA_DIR / "ethiopia_jobs_clean.csv"
DEFAULT_SOURCE_NAME = "etcareers"

EXPECTED_COLUMNS = [
    "title",
    "company",
    "location",
    "category",
    "job_type",
    "experience_level",
    "posted_date",
    "deadline",
    "description",
    "source",
    "url",
]
