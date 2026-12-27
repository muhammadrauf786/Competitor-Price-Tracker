# Competitor Price Tracker: Shopify Snapshot Sketch

A Python sketch of competitor price tracking: page through a Shopify public products feed, append variant prices to a CSV history, and ask a language model to narrate one SKU price history.

Write-up with honest limits: https://muhammadrauf.com/competitor-price-tracker-shopify-price-history/

## Honest scope first

This is a snapshot sketch, not price intelligence a merchant can reprice from. The feed reading shape is sound. Matching, identity, completeness, and statistics need building.

- Whole catalogue, not fifty matched products: no CSV watchlist, product URL parser, matching table, pack size, or shipping terms. Every variant is saved, signal and noise together.
- The word mock anywhere invents a shirt: any address containing that text returns one invented Cool Shirt, and the default run saves it into history.csv unlabelled, indistinguishable from a real observation.
- Pagination ends in silence: blocked, disabled, wrong domain, and finished catalogue all return an empty list, partial snapshots are saved as complete, and a store ignoring the page parameter loops forever with no page cap or deduplication.
- A SKU is not an identity: no product id, variant id, handle, barcode, or currency is stored, blank SKUs become UNKNOWN, history lookup ignores store, compare at price is discarded, missing price becomes zero, money is a float.
- The warehouse rewrites itself: every run reads and rewrites the whole CSV, same day reruns duplicate, no timestamp, timezone, run id, atomic write, or schema migration, spreadsheet formula injection through titles is unsanitised. History is gitignored, which is good.
- Friday is a story prompt: analysis sends date and price for all rows ever saved under a SKU, calls it thirty day history, never computes weekday, baseline, sample size, or confidence. Mock analysis is labelled, but client construction can raise before that fallback. Hardcoded older model, unbounded history, raw provider errors.
- Rotating three user agent strings is not Cloudflare evasion, and store terms, polite cadence, and 429 handling are unaddressed. The single test covers only the mock path. Pytest is not in requirements, nothing is pinned.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly and nothing is backdated.

## What is in the code

- Shopify scraper paging the public products feed at 250 per page with timeout and sleep between pages.
- Data manager appending variant rows to history.csv with pandas and reading SKU history back.
- Pricing analyst CLI that scrapes, saves, and optionally narrates one SKU history.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Competitor-Price-Tracker.git
cd Competitor-Price-Tracker
pip install -r requirements.txt
python -m src.pricing_ai --url "https://their-shopify-store.com" --analyze "SHIRT-01"
```

Treat output as a sketch only. Never reprice from it, check the store terms before collecting, and keep mock rows out of any real history.

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

No environment example or boot time validation is committed. Use placeholders only in documentation, never a real secret or key.

## Testing

One test checks the mock scraper path. Before real use, add tests for pagination failure, duplicate rerun, blank SKU, malformed price, mock isolation, and multi store SKU separation. Pytest must be added to requirements first.

Dependencies, Shopify stores, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Label or isolate mock data, warn on the default run.
2. Watchlist matching by variant id, barcode, pack size, shipping.
3. Snapshot status with partial flag and page cap.
4. Variant identity, currency, compare at price, decimal amounts.
5. Idempotent daily history with UTC timestamp and atomic writes.
6. Diffs and alerts computed in code.
7. Statistics before model narration, with sample size and confidence.
8. Pin dependencies, add pytest, test the branches that matter.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample stores and SKUs only in issues and tests, never real merchant data or keys.

## License

MIT, see [LICENSE](LICENSE).
