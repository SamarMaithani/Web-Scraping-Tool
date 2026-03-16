import requests
from bs4 import BeautifulSoup
import re
import pandas as pd
import validators
import logging

# Logging setup
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


# URL VALIDATION
def validate_url(url):
    if validators.url(url):
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            if response.status_code == 200:
                return True
        except requests.exceptions.RequestException:
            pass
    return False


# EXTRACT EMAILS
def extract_emails(text):
    email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    return list(set(re.findall(email_pattern, text)))


# EXTRACT PHONE NUMBERS
def extract_phones(text):
    phone_pattern = r"\+?\d[\d\s\-\(\)]{8,}\d"
    return list(set(re.findall(phone_pattern, text)))

# EXTRACT SOCIALS
def extract_social_links(soup):

    social = {
        "linkedin": [],
        "twitter": [],
        "facebook": [],
        "instagram": [],
        "youtube": [],
    }

    for link in soup.find_all("a", href=True):

        href = link["href"].lower()

        if "linkedin.com" in href:
            social["linkedin"].append(link["href"])

        elif "twitter.com" in href or "x.com" in href:
            social["twitter"].append(link["href"])

        elif "facebook.com" in href:
            social["facebook"].append(link["href"])

        elif "instagram.com" in href:
            social["instagram"].append(link["href"])

        elif "youtube.com" in href:
            social["youtube"].append(link["href"])

    return social


# SCRAPE COMPANY PAGE
def scrape_company(url):

    data = {
        "company_name": None,
        "website": url,
        "emails": [],
        "phones": [],
        "linkedin": [],
        "twitter": [],
        "facebook": [],
        "instagram": [],
        "youtube": [],
    }

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        # Company Name
        if soup.title:
            data["company_name"] = soup.title.text.strip()

        page_text = soup.get_text()

        # Email extraction
        data["emails"] = extract_emails(page_text)

        # Phone extraction
        data["phones"] = extract_phones(page_text)

        # Social media extraction
        social_links = extract_social_links(soup)

        data.update(social_links)

    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to scrape {url}: {e}")

    return data


# MAIN PIPELINE
def run_scraper(urls):

    results = []

    for url in urls:

        if validate_url(url):

            logging.info(f"Scraping {url}")
            company_data = scrape_company(url)
            results.append(company_data)

        else:
            logging.warning(f"Invalid URL skipped: {url}")

    return results


# SAVE RESULTS
def save_results(data):

    df = pd.DataFrame(data)

    df.to_csv("companies.csv", index=False)
    df.to_json("companies.json", orient="records", indent=2)

    print("Saved results to companies.csv and companies.json")


# RUN
if __name__ == "__main__":

    urls = [
        "https://openai.com",
        "https://databricks.com",
        "https://www.infosys.com",
        "https://www.wipro.com",
        "https://www.hsbc.com"
    ]

    data = run_scraper(urls)

    save_results(data)