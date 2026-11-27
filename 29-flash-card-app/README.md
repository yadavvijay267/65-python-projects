# Flash Card App

A Tkinter flash card app for learning French vocabulary, in the course style.

## What It Does
- Loads French/English word pairs from `data/french_words.csv` (60 common pairs included).
- Shows a French word on the front of the card and flips to the English translation after 3 seconds.
- **Right (✔) button:** you knew the word — it is removed from the learning list and progress is saved to `data/words_to_learn.csv`.
- **Wrong (✘) button:** show the next card and keep the word in the list.
- On the next run, the app resumes from `data/words_to_learn.csv` if it exists.

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
Images live in `images/` (`card_front.png`, `card_back.png`, `right.png`, `wrong.png`). Simple placeholder images generated with Pillow are included so the app runs out of the box — replace them with the course images using the same filenames if you prefer.

## Requirements
- Python 3.8+
- Tkinter (included with Python)
- pandas (see requirements.txt)
