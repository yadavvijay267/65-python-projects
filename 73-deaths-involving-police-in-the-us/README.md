# Deaths Involving Police in the US

A pandas + seaborn/plotly analysis in the course format: data cleaning (dates, numeric ages, missing race/gender), breakdowns by race, gender, signs of mental illness, threat level and body camera, plus charts saved as files (`deaths_by_race.png`, `deaths_by_gender.png`, `poverty_vs_race_by_state.png`, and an interactive `deaths_by_race_plotly.html`).

## Sample Data — Please Read

The included CSVs are **small, clearly labelled SAMPLES** (30 rows in `deaths_by_police_us.csv` with fictional/sample names, and 10 states in `race_and_poverty_by_state.csv`) in the same format as the course datasets, so the script runs immediately. Do not treat the sample numbers as real statistics.

## Full Dataset Sources

- Full police deaths dataset: the Washington Post's police shootings database (github.com/washingtonpost/data-police-shootings) and the course's Kaggle dataset "Deaths Involving Police in the US" (`deaths_by_police_us.csv`, originally from The Guardian's "The Counted" project).
- Race and poverty by state: US Census Bureau American Community Survey data, as packaged in the course files.

Download the full files, keep the same column names, and replace the samples to run the same script on the complete data.

## How to Run

```bash
pip install -r requirements.txt
python3 main.py
```

## Requirements

Python 3.8+, pandas, matplotlib, seaborn and plotly (see requirements.txt).
