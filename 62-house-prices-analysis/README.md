# House Prices Analysis

## What it does
Explores the classic Boston housing dataset with pandas and seaborn — summary statistics, missing-value checks, correlations with price, a price-distribution histogram, regression plots for the strongest predictors (average rooms `RM` and lower-status population percentage `LSTAT`) and a pairplot — then trains a scikit-learn `LinearRegression` model on a train/test split and prints its R² score, RMSE and coefficients.

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts are written to the `output/` folder.

## Requirements
Python 3.9+, pandas, numpy, matplotlib, seaborn and scikit-learn (see `requirements.txt`).

## Dataset
`data/boston.csv` is a small sample (36 realistic rows) in the course format with the Boston housing columns: CRIM, ZN, INDUS, CHAS, NOX, RM, AGE, DIS, RAD, TAX, PTRATIO, B, LSTAT and the target PRICE (median home value in $1000s). The full dataset (506 rows) is the original Boston Housing dataset from the UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/13/boston+housing — it also ships with the "100 Days of Code" course resources as `boston.csv`.
