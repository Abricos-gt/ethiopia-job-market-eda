# Web Scraping and EDA of Job Market Trends in Ethiopia

This project supports **Sustainable Development Goal 8: Decent Work and Economic Growth** by collecting and analyzing job vacancy data from [ETCareers](https://etcareers.com/jobs). It combines web scraping, data cleaning, regex-based text processing, exploratory data analysis, and visualization to study job-market trends in Ethiopia.

## Project Objectives

- Scrape job listings from `etcareers.com` into a structured CSV dataset.
- Extract key fields such as job title, company, location, deadline, job type, and posting URL.
- Clean and standardize scraped data using `pandas`, `numpy`, and regex processing.
- Analyze sector trends, location distribution, experience demand, and skill frequency.
- Generate clear visualizations using `matplotlib` and project-ready summary tables.
- Keep the workflow reproducible so the scraper can be rerun as new postings appear.

## Repository Structure

```text
ethiopia-job-market-eda/
|-- data/
|   |-- raw/                 # Original scraped or manually collected job-posting data
|   `-- processed/           # Cleaned analysis-ready datasets
|-- docs/
|   |-- data_dictionary.md   # Expected columns and definitions
|   `-- methodology.md       # Analysis workflow and assumptions
|-- notebooks/               # Exploratory notebooks
|-- reports/
|   `-- figures/             # Generated charts
|-- src/
|   `-- ethiopia_job_market_eda/
|       |-- clean.py         # Cleaning pipeline
|       |-- cli.py           # Scrape and analysis command-line runner
|       |-- config.py        # Project paths and schema
|       |-- eda.py           # Summary-table helpers
|       |-- scraper.py       # Web scraper helpers
|       |-- text_processing.py # Regex skill and experience extraction
|       `-- visualization.py # Chart generation
|-- requirements.txt
`-- pyproject.toml
```

## Scraping Workflow

Run the scraper against the ETCareers jobs page:

```powershell
python -m ethiopia_job_market_eda.cli scrape "https://etcareers.com/jobs" --source "etcareers"
```

To scrape multiple ETCareers listing pages:

```powershell
python -m ethiopia_job_market_eda.cli scrape "https://etcareers.com/jobs?page=1" "https://etcareers.com/jobs?page=2" --source "etcareers"
```

The scraper saves raw results to:

```text
data/raw/ethiopia_jobs_raw.csv
```

The scraper uses common job-card selectors as a starting point. If ETCareers changes its HTML structure, update `src/ethiopia_job_market_eda/scraper.py` with the current page selectors.

## Scraped Data Fields

The raw scraper output is designed around these fields:

```text
title, company, location, category, job_type, experience_level,
posted_date, deadline, description, source, url
```

Missing columns are added automatically, so the pipeline can still run on partial datasets. See [docs/data_dictionary.md](docs/data_dictionary.md) for field definitions.

## Setup

Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

## Run the Analysis Pipeline

```powershell
python -m ethiopia_job_market_eda.cli analyze
```

To use a different raw CSV:

```powershell
python -m ethiopia_job_market_eda.cli analyze --input path\to\jobs.csv --output data\processed\ethiopia_jobs_clean.csv
```

The analysis pipeline will:

1. Standardize column names.
2. Add missing expected columns.
3. Clean whitespace and empty text values.
4. Parse posting and deadline dates.
5. Remove duplicate postings.
6. Save the cleaned dataset to `data/processed/ethiopia_jobs_clean.csv`.
7. Print summary tables and save charts to `reports/figures/`.
8. Extract skill mentions from descriptions using regex patterns.

## Analysis Questions After Scraping

This project is designed around these EDA questions:

- Which sectors or job categories are most active on ETCareers?
- Which Ethiopian locations have the highest concentration of postings?
- What experience levels are employers asking for most often?
- Which technical and soft skills appear most frequently in job descriptions?
- What do the scraped vacancies suggest about decent work and employment opportunities in Ethiopia?

## Current Status

The repository contains a reusable scraper scaffold and analysis pipeline for ETCareers job vacancy data. The next major step is validating the scraper selectors against the live ETCareers HTML and expanding the regex skill extraction rules.

## Notes

Raw and processed data files are ignored by Git to avoid committing large or private datasets. Respect website terms of service and robots.txt before scraping, and use polite delays between requests.
