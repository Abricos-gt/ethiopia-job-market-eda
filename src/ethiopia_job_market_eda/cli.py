"""Command-line entry points for scraping, cleaning, and reporting."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from .clean import clean_jobs
from .config import CLEAN_JOBS_FILE, RAW_JOBS_FILE
from .eda import build_summary_tables
from .scraper import scrape_listing_pages
from .visualization import create_standard_figures


def run_analysis(input_path: Path = RAW_JOBS_FILE, output_path: Path = CLEAN_JOBS_FILE) -> None:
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


def run_scraper(urls: list[str], output_path: Path = RAW_JOBS_FILE, source: str = "etcareers") -> None:
    """Scrape listing pages and save raw job postings."""
    scraped = scrape_listing_pages(urls=urls, output_path=output_path, source=source)
    print(f"Saved raw scraped dataset: {output_path}")
    print(f"Rows scraped: {len(scraped):,}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Scrape and analyze Ethiopia job-market postings.")
    subparsers = parser.add_subparsers(dest="command")

    scrape_parser = subparsers.add_parser("scrape", help="Scrape job listing pages into a raw CSV.")
    scrape_parser.add_argument("urls", nargs="+", help="One or more job listing page URLs.")
    scrape_parser.add_argument("--output", type=Path, default=RAW_JOBS_FILE, help="Path for raw scraped CSV output.")
    scrape_parser.add_argument("--source", default="etcareers", help="Source label to store in the dataset.")

    analyze_parser = subparsers.add_parser("analyze", help="Clean raw data and generate summaries.")
    analyze_parser.add_argument("--input", type=Path, default=RAW_JOBS_FILE, help="Path to raw jobs CSV file.")
    analyze_parser.add_argument("--output", type=Path, default=CLEAN_JOBS_FILE, help="Path for cleaned CSV output.")
    return parser.parse_args()


def main() -> None:
    """Run the command-line pipeline."""
    args = parse_args()
    if args.command == "scrape":
        run_scraper(urls=args.urls, output_path=args.output, source=args.source)
    else:
        run_analysis(input_path=getattr(args, "input", RAW_JOBS_FILE), output_path=getattr(args, "output", CLEAN_JOBS_FILE))


if __name__ == "__main__":
    main()
