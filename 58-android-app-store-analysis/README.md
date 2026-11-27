# Android App Store Analysis

## What it does
Cleans and explores a Google Play Store apps dataset with pandas, following the course workflow: dropping duplicate rows, dropping rows with a missing rating, and converting the `Reviews`, `Installs` and `Price` columns from messy text (values like `1,000,000+` and `$4.99`) into numbers. It then summarises apps by category and saves bar and pie charts as PNG files.

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts and a `category_summary.csv` are written to the `output/` folder.

## Requirements
Python 3.9+, pandas, numpy and matplotlib (see `requirements.txt`).

## Dataset
`data/apps.csv` is a small sample (25 rows, including intentional duplicates and a missing rating so the cleaning steps have something to do) with the full Google Play column set: App, Category, Rating, Reviews, Size, Installs, Type, Price, Content Rating, Genres, Last Updated, Current Ver, Android Ver. The full dataset is the well-known "Google Play Store Apps" dataset on Kaggle: https://www.kaggle.com/datasets/lava18/google-play-store-apps — download `googleplaystore.csv`, rename it to `apps.csv`, and place it in `data/`.
