# Handwashing Analysis

## What it does
Reproduces the famous Dr Ignaz Semmelweis analysis from the course: it loads monthly births and deaths for the two clinics of Vienna General Hospital, computes the proportion of births ending in death at each clinic, compares Clinic 1 with Clinic 2, and compares Clinic 1 before and after handwashing was introduced in June 1847 — including the percentage drop in deaths and an estimate of lives saved per month. Two charts are saved as PNG files.

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts are written to the `output/` folder.

## Requirements
Python 3.9+, pandas, numpy and matplotlib (see `requirements.txt`).

## Dataset
`data/monthly_deaths.csv` is a small sample in the course format — `date`, `births`, `deaths_1`, `deaths_2` — with monthly rows spanning 1846-1849, i.e. both sides of the June 1847 handwashing introduction, with realistic death rates (around 10% at Clinic 1 before, around 2% after). The full historical dataset is the Semmelweis data distributed with the "100 Days of Code" course and the DataCamp "Dr. Semmelweis and the Discovery of Handwashing" project, originally from Semmelweis's published records of Vienna General Hospital (1841-1849).
