# Programming Language Data Analysis
## What It Does
Pandas + Matplotlib analysis from the course (notebook steps converted to a script): loads Stack Overflow post counts from `QueryResults.csv`, totals posts per language, reshapes the data with a pivot table (one column per language, one row per month), then plots both the raw monthly counts and a 6-month rolling-mean smoothed chart to compare python, java and javascript popularity over time.
## How to Run
```bash
pip install -r requirements.txt
python main.py
# outputs: posts_raw.png, posts_smoothed.png, pivot.csv
```
## Requirements
Python 3.10+, packages in `requirements.txt`: pandas, matplotlib. A sample dataset is included with the course columns DATE, TAG, POSTS - monthly rows for python/java/javascript, 2015-2020. To use the full original Stack Overflow export, replace `QueryResults.csv` with a file in the same format.
