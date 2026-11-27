# Google Dinosaur Game Bot

A bot that plays Chrome's offline dinosaur game (chrome://dino). It repeatedly screenshots a small region ahead of the dinosaur with Pillow, checks for a cluster of dark pixels (a cactus or bird), and presses Space with pyautogui to jump.

## Setup and Safety — Read First

- The bot **only runs when you start it**; nothing runs in the background.
- `DETECTION_BOX` coordinates in `main.py` are **placeholders to calibrate** for your screen, browser zoom and window position. Use a screenshot tool or `pyautogui.position()` to find the box just ahead of the dinosaur on your setup.
- Start the game at `chrome://dino` (or disconnect the internet and reload Chrome). You get 3 seconds after starting the bot to switch to the game window.
- **Stop it any time:** press Ctrl+C, or slam the mouse into a screen corner — pyautogui's fail-safe is enabled on purpose.
- A display and a desktop session are required; it cannot run headless.

## How to Run

```bash
pip install -r requirements.txt
python3 main.py
```

## Requirements

Python 3.8+, pyautogui and Pillow (see requirements.txt).
