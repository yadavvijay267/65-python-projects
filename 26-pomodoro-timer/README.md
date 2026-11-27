# Pomodoro Timer

A Tkinter Pomodoro timer based on the classic tomato timer from the course.

## What It Does
- 25 minutes of work, 5 minutes short break, and a 20 minute long break after every 4 work sessions (8 reps).
- Shows a countdown on a tomato image, switches the title between Work and Break, adds a checkmark (✔) for each completed work session, and has Start and Reset buttons.

## How to Run
```bash
python main.py
```
Click **Start** to begin the cycle and **Reset** to stop and clear it.

## About tomato.png
This folder includes a `tomato.png` generated programmatically as a simple placeholder (red tomato-style circle). The code loads it in course form with `PhotoImage(file="tomato.png")` and falls back to a drawn circle if the file is missing. You can replace `tomato.png` with the course's original tomato image — keep the same filename and keep it 200x224 or similar so it fits the canvas.

## Requirements
- Python 3.8+
- Tkinter (included with Python)
- Pillow is only needed if you want to regenerate the placeholder image — it is not needed to run the timer.
