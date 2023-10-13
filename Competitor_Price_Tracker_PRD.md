# Product Requirements Document (PRD)

**Project Title:** Competitor Price Tracker
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** E-commerce Managers, Dropshippers.

## 1. Executive Summary & Objective
E-commerce is a race to the bottom. The "Competitor Price Tracker" takes a CSV of 50 product URLs from a competitor's Shopify store. It scrapes the current price and stock status daily. The AI analyzes the pricing strategy (e.g., "They drop prices by 10% every Friday") and generates an actionable Pandas pricing report.

## 2. Core Features & Capabilities
- **Shopify JSON Scraping:** Shopify stores expose a hidden `/products.json` endpoint that is much easier and faster to scrape than raw HTML.
- **Data Warehousing:** Appends daily pricing data to a master `history.csv` file using Pandas.
- **Strategy Analysis:** The LLM reviews the 30-day price history for specific SKUs to detect patterns or dynamic pricing algorithms.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** E-commerce Data Warehousing.
- **Dependencies:** `requests`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Competitor_Price_Tracker/
├── Competitor_Price_Tracker_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── shopify_scraper.py
│   ├── data_manager.py
│   └── pricing_ai.py
└── tests/
    ├── __init__.py
    └── test_tracker.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "E-commerce Automation" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Competitor Price Tracker`.
  - **Commit 2:** Message: `Add Shopify products.json scraping and Pandas storage`.
  - **Commit 3:** Message: `Add LLM pricing strategy analysis module`.

## 5. Security & Edge Cases
- **IP Blocking:** While `/products.json` is public, polling it 500 times a minute will trigger Shopify's Cloudflare protection. The script MUST include a `time.sleep(2)` between requests and use rotating User-Agents.
