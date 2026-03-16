# Web Scraping Tool

## Overview

Built a Python-based web scraping tool designed to **fetch company details from a set of seed URLs and extract structured information** from their websites.

The tool automatically collects key company data such as:

* Company name
* Website URL
* Contact information (emails and phone numbers)
* Social media profiles (LinkedIn, Twitter/X, Facebook, Instagram, YouTube)

The extracted data is stored in **structured formats (CSV and JSON)** so it can be easily analyzed or integrated into other systems.

# Features Implemented

Users can directly provide a list of urls of the company websites.

Example:

```
https://openai.com
https://databricks.com
```

The scraper will process each URL and extract company data.

### Input Validation

Before scraping, each URL is validated by:

* Checking correct URL formatting
* Attempting a connection to confirm the site is reachable

Invalid or unreachable URLs are skipped.

---

# Data Extraction Levels Implemented

The system currently implements **Level 1 (Basic Extraction)** and a small part of **Level 2 (Medium Data Extraction)**.

---

## Level 1 — Basic Extraction

The following core fields are extracted from each company website:

### Company Name

Extracted primarily from the HTML `<title>` tag.

Example:

```
<title>OpenAI</title>
```

### Website URL

The source URL being scraped.


### Email Addresses

Detected using regular expressions that match standard email patterns.

Example:

```
info@company.com
contact@startup.ai
```

### Phone Numbers

Detected using regex patterns to capture phone numbers.

Example:

```
+1 555 123 4567
+44 20 1234 5678
```

---

## Level 2 — Medium Data Extraction

The only thing we extracted for the Level 2 are the **social media profiles**.

### Social Media Profiles

The scraper scans all hyperlinks on the page and identifies links belonging to major platforms:

Supported platforms include:

* LinkedIn
* Twitter/X
* Facebook
* Instagram
* YouTube

Example extracted links:

```
https://linkedin.com/company/openai
https://twitter.com/openai
```


# Output Format

The extracted company data is exported in two formats:
- CSV
- JSON

## CSV Output 

Example:

```
company_name,website,emails,phones,linkedin,twitter,location
OpenAI,https://openai.com,info@openai.com,,https://linkedin.com/company/openai,https://twitter.com/openai,San Francisco, USA
```

## JSON Output

Example:

```
[
  {
    "company_name": "OpenAI",
    "website": "https://openai.com",
    "emails": ["info@openai.com"],
    "phones": [],
    "linkedin": ["https://linkedin.com/company/openai"],
    "twitter": ["https://twitter.com/openai"],
    "location": "San Francisco, USA"
  }
]
```

---

# Setup Instructions

## 1. Install Python & its Dependencies

Dependencies include:

* `requests` – HTTP requests for webpage retrieval
* `BeautifulSoup` – HTML parsing
* `pandas` – data storage and export
* `validators` – URL validation

---

# Execution Instructions

## Run the Python program.

```
python main.py
```

---

## Running with the set of URLs

Example:

```
urls = [
    "https://openai.com",
    "https://databricks.com"
]

data = run_scraper(urls)
```

The scraper will process each website directly.

---

# Error Handling

The scraper includes mechanisms to handle common web scraping issues.

### Network Errors

Handled using exception handling around HTTP requests.

Example log:

```
ERROR: Failed to scrape https://example.com
```

### Invalid URLs

Skipped after validation.

Example log:

```
WARNING: Invalid URL skipped
```

### Missing Data

If a field cannot be found, the system stores an empty value instead of failing.

---

# Design Decisions

---

## 1. Use of Regular Expressions

Regex is used for detecting and extracting:

* Emails
* Phone numbers
* 
---

## 2. Hyperlink-Based Social Media Detection

Social media profiles are identified by scanning all anchor links on the page.

Example:

```
<a href="https://linkedin.com/company/example">
```

## 4. Structured Data Output

Results are exported as CSV and JSON because these formats are:

* easy to analyze
* compatible with data pipelines
* usable in analytics tools

---

# Assumptions

The project makes several assumptions:

1. Company websites contain at least some contact information in their HTML.
2. Emails and phone numbers are present & appear in text format rather than images.
3. Social media links are present & appear as hyperlinks on the page.
4. Company names can be approximated using the page `<title>` tag.

These assumptions allow the scraper to remain simple while still extracting useful information.
