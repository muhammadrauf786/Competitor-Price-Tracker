# Competitor Price Tracker

An E-commerce Automation tool designed for store owners and dropshippers to monitor competitor pricing strategies. It connects to Shopify's public `/products.json` endpoint to rapidly pull inventory data, stores it locally using Pandas, and uses an LLM to detect dynamic pricing algorithms (like weekend sales or algorithmic repricing).

## Features
- **Shopify JSON Scraping:** Extremely fast scraping using the native JSON endpoint instead of heavy HTML parsing.
- **Data Warehousing:** Appends daily snapshots to a growing `history.csv` dataset.
- **AI Strategy Analysis:** Analyzes historical pricing data for a specific SKU to uncover the competitor's pricing strategy.
- **Cloudflare Evasion:** Uses `time.sleep()` and rotating User-Agents to prevent IP blocking.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline to scrape today's prices:
```bash
python -m src.pricing_ai --url "https://their-shopify-store.com"
```

Analyze a specific SKU's 30-day strategy:
```bash
python -m src.pricing_ai --url "https://their-shopify-store.com" --analyze "SHIRT-01"
```
