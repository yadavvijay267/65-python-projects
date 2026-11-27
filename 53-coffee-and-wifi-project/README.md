# Coffee & Wifi Project

## What It Does
Flask + WTForms site from the course for finding work-friendly cafes. The home page links to a cafes listing read from `cafes.csv`, showing coffee (☕), wifi (💪) and power (🔌) emoji ratings. The Add page has a validated WTForms form (including a URL check for the Maps link) that appends a new cafe row to the CSV.

## How to Run
```bash
pip install -r requirements.txt
python main.py
# open http://127.0.0.1:5000/
```

## Requirements
Python 3.10+, packages in `requirements.txt`: flask, bootstrap-flask, flask-wtf. Data lives in `cafes.csv` with columns: Cafe Name, Location, Open, Close, Coffee, Wifi, Power (sample rows included).
