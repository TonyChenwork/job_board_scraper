# We Work Remotely Job Board Scraper

A beginner-friendly web scraping project built with Python and Playwright.

This scraper opens the We Work Remotely job board, extracts remote job listings from a selected category page, filters out advertisement listings, and exports structured job data into a CSV file.

## Project Overview

This project focuses on scraping job listing data from a real-world job board website.

Unlike simple practice websites, We Work Remotely contains promoted listings, advertisement cards, mixed HTML structures, and real job data. This project practices how to identify useful listing elements, skip ad listings, extract structured fields, and export clean data.

## Target Website

```text
https://weworkremotely.com/categories/remote-product-jobs
```

## Features

* Open We Work Remotely automatically
* Scrape job listing cards from the page
* Skip advertisement listings
* Extract job title
* Extract company name
* Extract company location / headquarters
* Extract job tags
* Extract job detail link
* Convert relative job links into full URLs
* Export results to CSV
* Use function-based scraper structure
* Add safe text extraction for optional fields
* Add safe attribute extraction for links
* Handle missing fields without stopping the scraper
* Save failed item records to `failed_jobs.csv`

## Technologies

* Python
* Playwright
* CSV

## Output Fields

| Field     | Description                    |
| --------- | ------------------------------ |
| job_title | The title of the job listing   |
| company   | Company name                   |
| location  | Company location/headquarters  |
| tags      | Job tags such as Full-Time etc |
| job_link  | Full job detail page URL       |

## Project Structure

```text
job_board_scraper/
│
├── job_board_scraper.py
├── data.csv
├── failed_jobs.csv
└── README.md
```

## How It Works

The scraper follows this workflow:

```text
Open job category page
↓
Find all job listing containers
↓
Skip advertisement listings
↓
Extract job title, company, location, tags, and link
↓
Save results to CSV
```

## Key Selectors Used

### Job Card

```text
.new-listing-container
```

### Job Title

```text
.new-listing__header__title
```

### Company Name

```text
.new-listing__company-name
```

### Location

```text
.new-listing__company-headquarters
```

### Tags

```text
.new-listing__categories__category
```

### Normal Job Link

```text
a.listing-link--unlocked
```

## Advertisement Filtering

The website contains promoted advertisement cards that look similar to normal job listings.

The scraper filters them by checking the listing class name:

```python
class_name = item.get_attribute("class") or ""

if "listing-ad" in class_name:
    continue
```

It also checks whether the job link starts with:

```text
/remote-jobs/
```

This helps skip ad links such as:

```text
/listing_ads/...
```

## Output

The scraper exports data to:

```text
data.csv
```

Example output fields:

```text
job_title, company, location, tags, job_link
```

## Learning Goals

This project focuses on:

* Scraping a real-world job board
* Reading and analyzing HTML structure
* Finding useful CSS selectors
* Filtering advertisement listings
* Handling relative URLs
* Extracting multiple fields from each listing card
* Saving structured data into CSV
* Writing cleaner function-based scraper code
* Adding safe helper functions for text and attribute extraction
* Recording failed items into a separate CSV file
* Improving scraper stability with item-level error handling

## Stability Improvements

The scraper includes helper functions for safer extraction:

```python
def get_text(item, selector):
    if item.locator(selector).count() > 0:
        return item.locator(selector).text_content().strip()
    return ""
```

```python
def get_attribute(item, selector, attr):
    if item.locator(selector).count() > 0:
        return item.locator(selector).get_attribute(attr) or ""
    return ""
```

These helpers prevent the scraper from crashing when optional fields are missing.

The scraper also records failed items in `failed_jobs.csv` instead of stopping the entire program.

## Version History

### v1.1

* Added `get_text()` helper for safer text extraction
* Added `get_attribute()` helper for safer link extraction
* Added item-level `try/except` handling inside `scrape_jobs()`
* Added `failed_jobs.csv` for failed item records
* Refactored CSV saving with `writer.writerows()`
* Improved scraper stability when fields are missing

### v1.0

* Added We Work Remotely job board scraper
* Scraped remote product job listings
* Extracted job title, company, location, tags, and job link
* Filtered out advertisement listings
* Exported results to CSV

## Notes

This project is part of a Playwright scraping practice series.

The main goal is not to scrape every possible field, but to practice a common commercial scraping pattern:

```text
Job listing page → Filter unwanted items → Extract structured data → Export CSV
```


Day 12 focused on stability: the scraper now handles missing fields more safely and records failed items without stopping the whole run.
