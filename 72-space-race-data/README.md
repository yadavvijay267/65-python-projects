# Space Race Data

A pandas + matplotlib analysis of historical space launches. The script parses the ISO `Date` column, counts launches per organisation and per year, reports mission success rates, and saves two charts: `launches_per_year.png` and `launches_per_organisation.png`.

The included `Space_Corrected.csv` is a **small sample** (30 realistic historical rows) in the course format — columns: Organisation, Location, Date, Detail, Status Rocket, Rocket, Status Mission — so the script runs immediately.

## Full Dataset Source

The full Space Race dataset used in the course is available on Kaggle as "Space Race" / `Space_Corrected.csv` (originally compiled from nextspaceflight.com launch records). Download it from Kaggle (search "Space Corrected csv") and replace the sample file, keeping the same column names.

## How to Run

```bash
pip install -r requirements.txt
python3 main.py
```

## Requirements

Python 3.8+, pandas and matplotlib (see requirements.txt).
