"""Command-line entry points for cleaning and reporting."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from .clean import clean_jobs
from .config import CLEAN_JOBS_FILE, RAW_JOBS_FILE
from .eda import build_summary_tables
from .visualization import create_standard_figures


def run_pipeline(input_path: Path = RAW_JOBS_FILE, output_path: Path = CLEAN_JOBS_FILE) -> None:
    """Clean raw job data, save outputs, and print summary tables."""
    if not input_path.exists():
        raise FileNotFoundError(
            f"Raw data file not found: {input_path}. "
            "Add a CSV file there or pass --input with another path."
        )

    raw = pd.read_csv(input_path)
    clean = clean_jobs(raw)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(output_path, index=False)

    print(f"Saved cleaned dataset: {output_path}")
    print(f"Rows: {len(clean):,}")
    print(f"Columns: {len(clean.columns):,}")

    for name, table in build_summary_tables(clean).items():
        print(f"\n{name}")
        print(table.to_string(index=False))

    figure_paths = create_standard_figures(clean)
    if figure_paths:
        print("\nSaved figures:")
        for path in figure_paths:
            print(f"- {path}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Run the Ethiopia Job Market EDA pipeline.")
    parser.add_argument("--input", type=Path, default=RAW_JOBS_FILE, help="Path to raw jobs CSV file.")
    parser.add_argument("--output", type=Path, default=CLEAN_JOBS_FILE, help="Path for cleaned CSV output.")
    return parser.parse_args()


def main() -> None:
    """Run the command-line pipeline."""
    args = parse_args()
    run_pipeline(input_path=args.input, output_path=args.output)


if __name__ == "__main__":
    main()
