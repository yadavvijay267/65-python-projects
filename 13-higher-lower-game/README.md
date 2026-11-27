# Higher Lower Game

A follower-count guessing game from Day 14 of "100 Days of Code: The Complete Python Pro Bootcamp".

## What it does

- Shows two accounts (A and B) from `game_data.py` — a name, description and country, but not their follower counts.
- You guess which account has more followers by typing `A` or `B`.
- Each correct guess adds 1 to your score streak, and account B becomes the next account A.
- One wrong guess ends the game and shows your final score.
- Uses the Higher/Lower and VS ASCII logos from `art.py`, and clears the screen between rounds.

The follower counts in `game_data.py` are the course's teaching data (in millions, as recorded for the course) — they are not live figures.

## How to run

```bash
python3 main.py
```

## Requirements

- Python 3. No third-party packages are needed.
