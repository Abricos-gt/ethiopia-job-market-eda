# ETCareers Scraper Notes

The scraper in `src/ethiopia_job_market_eda/scraper.py` is configured as a starting point for ETCareers job vacancy pages. It works best when postings are visible in the page source and can be parsed with BeautifulSoup.

## How It Works

1. `fetch_html()` downloads a listing page with a browser-like user agent.
2. `parse_job_cards()` searches for common job-card containers used by job boards.
3. Each card is parsed into a `JobPosting` record.
4. `scrape_listing_pages()` combines pages and writes `data/raw/ethiopia_jobs_raw.csv`.

## When to Customize

Customize selectors when ETCareers changes class names or page layout. The most important function is:

```python
parse_job_cards(html, base_url, source)
```

Update the `cards = soup.select(...)` line first, then adjust the selectors for title, company, location, deadline, and URL.

## Example Command

```powershell
python -m ethiopia_job_market_eda.cli scrape "https://etcareers.com/jobs" --source "etcareers"
```

Then run:

```powershell
python -m ethiopia_job_market_eda.cli analyze
```

## Limitations

- Dynamic JavaScript-heavy websites may require Playwright or Selenium.
- The generic selectors may need ETCareers-specific tuning after inspecting the live HTML.
- Some websites block automated requests, so always scrape politely and legally.
