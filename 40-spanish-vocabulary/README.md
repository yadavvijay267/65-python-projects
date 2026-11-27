# Spanish Vocabulary

A flash-card learning program for Spanish vocabulary. It mirrors the course Flash Card App (Tkinter card that flips after 3 seconds, tick/cross buttons, and a `words_to_learn.csv` progress file), but teaches Spanish instead of French.

It includes `spanish_words.csv` with 65 common Spanish/English word pairs.

## How to Run

1. GUI (needs a display): `python main.py`
   - A card shows a Spanish word and flips to English after 3 seconds.
   - Press "Known (tick)" if you knew it — the word is removed and the remaining words are saved to `words_to_learn.csv`, so next time you only practise the words you still need.
   - Press "Unknown (cross)" to move to the next card and keep the word in the list.
2. Console mode (no display needed): `python main.py --console`

## Requirements

- Python 3.10+ with Tkinter (included with most Python installs)
- No third-party packages and no API keys are needed.
