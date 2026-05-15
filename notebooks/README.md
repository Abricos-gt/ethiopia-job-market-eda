# Notebooks

Use this folder for exploratory notebooks. A good notebook sequence for this project is:

1. `01_data_collection.ipynb` - scrape or import raw job postings.
2. `02_scraper_validation.ipynb` - inspect scraped rows and tune selectors.
3. `03_data_cleaning.ipynb` - inspect quality issues and validate cleaning rules.
4. `04_exploratory_analysis.ipynb` - answer the core analysis questions.
5. `05_final_report.ipynb` - combine final charts, observations, and recommendations.

Keep reusable logic in `src/ethiopia_job_market_eda/` and use notebooks mainly for exploration, visuals, and explanation.
