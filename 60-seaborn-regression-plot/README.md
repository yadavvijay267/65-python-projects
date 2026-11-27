# Seaborn Regression Plot

## What it does
Cleans a deliberately "dirty" movie dataset with pandas — parsing mixed date formats, stripping `$` and commas from money columns, removing a duplicate movie and zero-budget rows — then uses seaborn's `regplot` to show how a film's production budget relates to its worldwide (and domestic) gross revenue, saving both regression scatterplots as PNG files.

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Plots are written to the `output/` folder.

## Requirements
Python 3.9+, pandas, numpy, matplotlib and seaborn (see `requirements.txt`).

## Dataset
`data/cost_revenue_dirty.csv` is a small sample (18 rows, including the dirty rows the cleaning steps are designed to fix) in the course's movie-data format: Release_Date, Movie_Title, USD_Production_Budget, USD_Worldwide_Gross, USD_Domestic_Gross. The full course dataset (`cost_revenue_dirty.csv`, thousands of films) is distributed with the "100 Days of Code: The Complete Python Pro Bootcamp" course resources on Udemy; the underlying figures originally come from The Numbers (https://www.the-numbers.com/).
