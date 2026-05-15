"""Regex-based text processing for job descriptions."""

from __future__ import annotations

import re
from collections import Counter

import pandas as pd


DEFAULT_SKILL_PATTERNS = {
    "python": r"\bpython\b",
    "sql": r"\bsql\b",
    "excel": r"\b(ms\s+excel|microsoft\s+excel|excel)\b",
    "power_bi": r"\b(power\s*bi|powerbi)\b",
    "tableau": r"\btableau\b",
    "data_analysis": r"\bdata\s+analysis\b",
    "project_management": r"\bproject\s+management\b",
    "communication": r"\bcommunication\b",
    "leadership": r"\bleadership\b",
    "accounting": r"\baccounting\b",
    "marketing": r"\bmarketing\b",
    "sales": r"\bsales\b",
}


EXPERIENCE_PATTERN = re.compile(r"\b(\d+)\+?\s*(?:year|years|yr|yrs)\b", flags=re.IGNORECASE)


def normalize_text(value: object) -> str:
    """Normalize text before regex matching."""
    if pd.isna(value):
        return ""
    text = str(value).lower()
    return re.sub(r"\s+", " ", text).strip()


def extract_skills(text: object, skill_patterns: dict[str, str] | None = None) -> list[str]:
    """Extract skill labels from text using regex patterns."""
    patterns = skill_patterns or DEFAULT_SKILL_PATTERNS
    normalized = normalize_text(text)
    return [skill for skill, pattern in patterns.items() if re.search(pattern, normalized, flags=re.IGNORECASE)]


def extract_years_experience(text: object) -> int | None:
    """Extract the first numeric years-of-experience requirement from text."""
    normalized = normalize_text(text)
    match = EXPERIENCE_PATTERN.search(normalized)
    if not match:
        return None
    return int(match.group(1))


def add_text_features(df: pd.DataFrame, text_column: str = "description") -> pd.DataFrame:
    """Add regex-derived skill and experience features to a job dataset."""
    enriched = df.copy()
    if text_column not in enriched.columns:
        enriched["skills"] = [[] for _ in range(len(enriched))]
        enriched["min_years_experience"] = pd.NA
        return enriched

    enriched["skills"] = enriched[text_column].apply(extract_skills)
    enriched["skill_count"] = enriched["skills"].apply(len)
    enriched["min_years_experience"] = enriched[text_column].apply(extract_years_experience)
    return enriched


def skill_frequency(df: pd.DataFrame, skills_column: str = "skills") -> pd.DataFrame:
    """Return skill frequency from a dataset with an extracted skills column."""
    if skills_column not in df.columns:
        return pd.DataFrame(columns=["skill", "count"])

    counter: Counter[str] = Counter()
    for skills in df[skills_column]:
        if isinstance(skills, list):
            counter.update(skills)

    return pd.DataFrame(counter.most_common(), columns=["skill", "count"])
