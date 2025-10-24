# Al Wataneya AE

UAE auto auction listings.

## What this is

Python scraper that collects structured data from **Al Wataneya AE**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `product_play.py` — entry point.

Run:

```bash
python product_play.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `alwataneya.ae.json` — scraped output (~0.0 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
