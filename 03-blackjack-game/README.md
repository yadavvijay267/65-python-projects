# Blackjack Game

## What It Does
A complete console Blackjack game following the course rules: an unlimited deck where Jack/Queen/King count as 10, an Ace counts as 11 or 1 (converted automatically when a hand would bust), and a two-card Ace + 10 is a Blackjack. The computer is the dealer and keeps drawing while its score is under 17. The Blackjack ASCII logo from `art.py` is shown at the start of each game, and you can play again as many times as you like.

## How to Run
```bash
python3 main.py
```
Answer `y` to start a game, then `y` to draw another card or `n` to pass and let the dealer play.

## Requirements
- Python 3
- No third-party packages are needed (only the standard library `random` and `os`), so there is no `requirements.txt`.
