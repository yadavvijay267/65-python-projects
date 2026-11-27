# Password Manager 2.0

The upgraded course password manager with JSON storage and search.

## What It Does
- Generates a strong random password and copies it to the clipboard.
- Saves credentials to `data.json` (created automatically on first save).
- Search: enter a website name and click **Search** to retrieve its email and password; the password is copied to the clipboard.
- Handles a missing `data.json`, a corrupted/empty file, and empty website/password fields with clear dialogs.

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
This folder includes a simple `logo.png` placeholder generated with Pillow. You can replace it with any 200x200 PNG named `logo.png`.

## Requirements
- Python 3.8+
- Tkinter (included with Python)
- pyperclip (see requirements.txt)

Note: Educational project only — `data.json` is not encrypted.
