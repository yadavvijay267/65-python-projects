# Password Manager

The course v1 Tkinter password manager: generate a strong random password, copy it to the clipboard, and save website credentials to a local text file.

## What It Does
- Generates a random password from letters, numbers, and symbols and copies it with pyperclip.
- Saves entries to `data.txt` in the form `website | email | password` after a confirmation dialog.
- Warns if the website or password field is empty. Search is not part of v1 — see Password Manager 2.0 for JSON storage and search.

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Requirements
- Python 3.8+
- Tkinter (included with Python)
- pyperclip (see requirements.txt)

Note: This is an educational project. `data.txt` is plain text — do not store real production passwords in it.
