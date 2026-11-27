# Hangman

## What It Does
The classic word-guessing game. A word is chosen at random from the word list in `hangman_words.py`; you guess one letter at a time, correct guesses are revealed in place, and each wrong guess costs one of your 6 lives and draws the next hangman stage from `hangman_art.py`. Letters you have already guessed are tracked, so repeating a guess does not cost a life. You win by revealing the whole word before the hangman is complete, and if you lose, the word is revealed.

## How to Run
```bash
python3 main.py
```
Type a single letter at each prompt and press Enter.

## Requirements
- Python 3
- No third-party packages are needed (only the standard library `random`), so there is no `requirements.txt`.
