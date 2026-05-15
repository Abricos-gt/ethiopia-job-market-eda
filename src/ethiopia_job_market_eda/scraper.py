"""Web scraping utilities for collecting Ethiopia job postings."""

from __future__ import annotations

import time
from dataclasses import asdict, dataclass
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

from .config import DEFAULT_SOURCE_NAME, RAW_JOBS_FILE


@dataclass
class JobPosting:
    """Normalized job-posting record produced by the scraper."""

    title: str | None = None
    company: str | None = None
    location: str | None = None
    category: str | None = None
    job_type: str | None = None
    experience_level: str | None = None
    posted_date: str | None = None
    deadline: str | None = None
    description: str | None = None
    source: str | None = None
    url: str | None = None


def fetch_html(url: str, timeout: int = 20) -> str:
    """Download one HTML page with a browser-like user agent."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; EthiopiaJobMarketResearchBot/0.1; "
            "+https://github.com/)"
        )
    }
    response = requests.get(url, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response.text


def first_text(parent: BeautifulSoup, selectors: list[str]) -> str | None:
    """Return stripped text from the first matching selector."""
    for selector in selectors:
        element = parent.select_one(selector)
        if element:
            text = element.get_text(" ", strip=True)
            if text:
                return text
    return None


def first_link(parent: BeautifulSoup, selectors: list[str], base_url: str) -> str | None:
    """Return an absolute URL from the first matching link selector."""
    for selector in selectors:
        element = parent.select_one(selector)
        if element and element.get("href"):
            return urljoin(base_url, element["href"])
    return None


def parse_job_cards(html: str, base_url: str, source: str = DEFAULT_SOURCE_NAME) -> list[JobPosting]:
    """Parse job cards from a listing page using common job-board selectors."""
    soup = BeautifulSoup(html, "lxml")
    cards = soup.select(".job, .job-card, .job-listing, article, .vacancy, .listing")

    postings: list[JobPosting] = []
    for card in cards:
        title = first_text(card, [".title", ".job-title", "h1", "h2", "h3", "a"])
        url = first_link(card, ["a.job-title", ".job-title a", "h2 a", "h3 a", "a"], base_url)

        if not title and not url:
            continue

        postings.append(
            JobPosting(
                title=title,
                company=first_text(card, [".company", ".company-name", ".employer", "[class*=company]"]),
                location=first_text(card, [".location", "[class*=location]", ".city"]),
                category=first_text(card, [".category", "[class*=category]"]),
                job_type=first_text(card, [".job-type", ".type", "[class*=type]"]),
                experience_level=first_text(card, [".experience", ".seniority", "[class*=experience]"]),
                posted_date=first_text(card, [".posted-date", ".date-posted", "[class*=posted]"]),
                deadline=first_text(card, [".deadline", ".closing-date", "[class*=deadline]"]),
                description=first_text(card, [".description", ".summary", "p"]),
                source=source,
                url=url,
            )
        )

    return postings


def scrape_listing_pages(
    urls: list[str],
    output_path=RAW_JOBS_FILE,
    source: str = DEFAULT_SOURCE_NAME,
    delay_seconds: float = 1.0,
) -> pd.DataFrame:
    """Scrape one or more job listing pages and save raw postings to CSV."""
    rows: list[dict[str, str | None]] = []

    for index, url in enumerate(urls, start=1):
        html = fetch_html(url)
        postings = parse_job_cards(html, base_url=url, source=source)
        rows.extend(asdict(posting) for posting in postings)

        if index < len(urls):
            time.sleep(delay_seconds)

    df = pd.DataFrame(rows)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df
