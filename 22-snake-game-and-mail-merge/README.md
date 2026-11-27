# Snake Game & Mail Merge — Mail Merge Project

## What It Does
An automated mail merge tool. It reads a template letter containing the placeholder `[name]` and a list of invited names, then generates one personalized letter per name in the `Output/ReadyToSend/` folder, with each file named `letter_for_<name>.txt`.

Note: In the course this day pairs the finished Snake Game (see the Snake Game Part 2 project) with this Mail Merge project; this folder contains the Mail Merge project in its standard course form.

## How to Run
```
python main.py
```
Run it from inside this project folder so the relative `Input/` and `Output/` paths resolve. Personalized letters will appear in `Output/ReadyToSend/`.

To customize: edit `Input/Letters/starting_letter.txt` (keep the `[name]` placeholder) and `Input/Names/invited_names.txt` (one name per line).

## Requirements
- Python 3.x
- No third-party packages required — uses only built-in file handling.
