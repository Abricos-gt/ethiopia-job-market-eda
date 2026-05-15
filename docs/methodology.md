# Scraping and Analysis Methodology

## Scope

The project scrapes job vacancy data from ETCareers, stores it as structured data, and analyzes employment trends in Ethiopia. The work is framed around **SDG 8: Decent Work and Economic Growth**. Each posting is treated as a signal of employer demand, not as a confirmed filled vacancy. Results should be interpreted as patterns in scraped ETCareers postings rather than the full Ethiopian labor market.

## Workflow

1. Select one or more ETCareers job listing pages.
2. Check ETCareers terms of service and robots.txt before scraping.
3. Scrape listing pages with `src/ethiopia_job_market_eda/scraper.py`.
4. Save the raw scraped data as `data/raw/ethiopia_jobs_raw.csv`.
5. Run the cleaning pipeline from `src/ethiopia_job_market_eda/clean.py`.
6. Use regex processing to extract or standardize skills, experience signals, and other text patterns from job descriptions.
7. Save the cleaned dataset as `data/processed/ethiopia_jobs_clean.csv`.
8. Generate summary tables with `src/ethiopia_job_market_eda/eda.py`.
9. Save visualizations to `reports/figures/`.

## Assumptions

- One row represents one job posting.
- The same posting can appear more than once, especially across job boards, so duplicate removal is required.
- ETCareers HTML structure may change, so scraper selectors should be validated before each major scrape.
- Location values may be inconsistent because job boards often mix city names, regions, remote work, and free-text notes.
- Experience-level labels may need project-specific standardization once raw data is available.
- Skill frequency depends on the quality of job descriptions and the regex patterns used for extraction.
- Missing salary data is expected because many postings do not publish compensation.

## Scraping Checks

- Confirm the listing page selectors capture real job cards.
- Validate that title and URL are present for most scraped rows.
- Use a short request delay between pages.
- Record the source website and scrape date in the notebook or report.
- Re-run a small scrape first before collecting many pages.

## Regex Processing

- Normalize text to lowercase before matching skills and experience terms.
- Use regex word boundaries to avoid false matches such as matching `r` inside another word.
- Group related skills where useful, for example `excel`, `microsoft excel`, and `ms excel`.
- Keep the skill keyword list documented so results are interpretable.
- Review unmatched high-frequency terms to improve the extraction rules.

## Recommended EDA Checks

- Count rows, columns, missing values, and duplicate records.
- Compare top locations, companies, categories, job types, and experience levels.
- Compare sector trends and skill frequency.
- Review time coverage before interpreting posting trends.
- Inspect examples from high-frequency categories to avoid misleading labels.
- Document collection dates and source websites whenever data is scraped.

## Ethical and Practical Notes

- Respect each website's terms of service and robots.txt when scraping.
- Avoid publishing personal contact details from job postings unless they are already intended for public application use.
- Keep raw data out of Git when it may be large, copyrighted, or sensitive.
- Cite source websites in the final report or notebook.
