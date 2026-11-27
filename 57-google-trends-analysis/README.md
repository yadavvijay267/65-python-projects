# Google Trends Analysis

## What it does
Analyses Google Trends search-interest data with pandas and matplotlib: it loads monthly interest scores (0-100) for several search terms, reshapes the data from wide to long format, finds each term's peak month, computes 6-month rolling means, and saves comparison charts as PNG files in `output/`.

## How to run
```bash
pip install -r requirements.txt
python main.py
```
Charts are written to the `output/` folder. An optional `fetch_live.py` shows how to download fresh data with the `pytrends` library instead of using the included files.

## Requirements
Python 3.9+, pandas, numpy and matplotlib (see `requirements.txt`). `pytrends` is optional and only needed for live fetching.

## Dataset
`data/search_trends.csv` and `data/bitcoin_trends.csv` are small sample exports in the pytrends/Google Trends export format (a `Month` column plus one interest column per search term, monthly rows). The full dataset comes from [Google Trends](https://trends.google.com/) itself: search for any terms, set the time range, and use the download icon to export the CSV, or run `fetch_live.py` with `pytrends` to pull the same data programmatically.
