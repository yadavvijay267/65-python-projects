# Number Guess — High or Low

## What It Does
Flask web version of the guessing game from the course. The server picks a random number 0–9. Visit `/` for instructions, then guess by visiting `/5` (any digit 0–9). You get "Too high", "Too low", or "You found me!" with a GIF in the course style. A correct guess starts a new round with a new number.

## How to Run
```bash
pip install -r requirements.txt
python main.py
# open http://127.0.0.1:5000/
```

## Requirements
Python 3.10+, Flask (see `requirements.txt`).
