# Methodology

## Scope

The project studies online job postings related to Ethiopia. Each posting is treated as a signal of employer demand, not as a confirmed filled vacancy. Results should be interpreted as patterns in collected postings rather than the full labor market.

## Workflow

1. Collect job postings from one or more public job-board sources.
2. Save the raw data as `data/raw/ethiopia_jobs_raw.csv`.
3. Run the cleaning pipeline from `src/ethiopia_job_market_eda/clean.py`.
4. Save the cleaned dataset as `data/processed/ethiopia_jobs_clean.csv`.
5. Generate summary tables with `src/ethiopia_job_market_eda/eda.py`.
6. Save visualizations to `reports/figures/`.
7. Use notebooks for deeper interpretation and narrative analysis.

## Assumptions

- One row represents one job posting.
- The same posting can appear more than once, especially across job boards, so duplicate removal is required.
- Location values may be inconsistent because job boards often mix city names, regions, remote work, and free-text notes.
- Experience-level labels may need project-specific standardization once raw data is available.
- Missing salary data is expected because many postings do not publish compensation.

## Recommended EDA Checks

- Count rows, columns, missing values, and duplicate records.
- Compare top locations, companies, categories, job types, and experience levels.
- Review time coverage before interpreting posting trends.
- Inspect examples from high-frequency categories to avoid misleading labels.
- Document collection dates and source websites whenever data is scraped.

## Ethical and Practical Notes

- Respect each website's terms of service and robots.txt when scraping.
- Avoid publishing personal contact details from job postings unless they are already intended for public application use.
- Keep raw data out of Git when it may be large, copyrighted, or sensitive.
- Cite source websites in the final report or notebook.
