# Text to Speech

A console program that reads text aloud with pyttsx3. Type text directly or read a text file (a `sample.txt` is included), and adjust the speaking rate and voice where available. If no speech engine is available on the machine, the program reports that clearly and falls back to printing the text instead of crashing.

## How to Run

```bash
pip install -r requirements.txt
python3 main.py
```

On Linux, pyttsx3 also needs a system engine such as espeak (`sudo apt install espeak`).

## Requirements

Python 3.8+ and pyttsx3 (see requirements.txt), plus a system speech engine.
