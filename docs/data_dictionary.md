# Data Dictionary

This project uses one row per job posting. The preferred raw file is `data/raw/ethiopia_jobs_raw.csv`, and the cleaned output is `data/processed/ethiopia_jobs_clean.csv`.

| Column | Type | Description |
| --- | --- | --- |
| `title` | text | Job title shown in the posting. |
| `company` | text | Hiring organization or recruiter. |
| `location` | text | City, region, remote status, or mixed location text. |
| `category` | text | Job category, industry, or functional area. |
| `job_type` | text | Employment type such as full-time, part-time, contract, internship, or temporary. |
| `experience_level` | text | Required seniority or years-of-experience band when available. |
| `posted_date` | date | Date the job was posted. Parsed into a date/time value during cleaning. |
| `deadline` | date | Application deadline. Parsed into a date/time value during cleaning. |
| `description` | text | Main job description, responsibilities, qualifications, or combined posting text. |
| `source` | text | Website, job board, or collection source. |
| `url` | text | Original posting URL. Used as the first duplicate-removal key. |
| `skills` | list | Regex-extracted skills from the job description. Generated during text processing. |
| `skill_count` | number | Count of extracted skills for a posting. Generated during text processing. |
| `min_years_experience` | number | First numeric years-of-experience requirement found in the description. |

For this project, the primary source is `etcareers.com`.

## Cleaning Rules

- Column names are converted to lowercase `snake_case`.
- Missing expected columns are added with empty values.
- Repeated whitespace is collapsed in text fields.
- Empty strings are converted to missing values.
- `posted_date` and `deadline` are parsed as dates when present.
- Duplicate rows are removed by `url`, then by `title`, `company`, `location`, and `deadline`.

## Suggested Future Fields

These fields are useful if the scraper or collection process can capture them:

| Column | Why it helps |
| --- | --- |
| `salary_min` and `salary_max` | Enables compensation analysis. |
| `currency` | Avoids mixing ETB, USD, and other currencies. |
| `skills` | Supports skill-demand analysis. |
| `education_requirement` | Helps measure degree and certification demand. |
| `application_method` | Shows whether companies prefer email, portal, or in-person application. |
