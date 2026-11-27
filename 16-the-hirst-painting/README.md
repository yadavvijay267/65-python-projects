# The Hirst Painting

A Damien Hirst-style spot painting from Day 18 of "100 Days of Code: The Complete Python Pro Bootcamp".

## What it does

- Uses Turtle graphics to draw a 10 × 10 grid of coloured spots (100 dots in total), each dot in a randomly chosen colour.
- Click the window when it finishes to close it.
- In the course, the colours are extracted from a photograph of a Hirst painting using the `colorgram` package. This version ships with a built-in palette in exactly that extracted format — a list of `(red, green, blue)` tuples — so it runs with no image file and no third-party packages.
- The colorgram extraction code is included in `main.py` as a commented-out block: install the package, add your own `image.jpg` next to `main.py`, and uncomment it to paint with colours from your own image.

## How to run

```bash
python3 main.py
```

A graphics display is required to see the painting (Turtle opens a window). On a headless machine the code still compiles and the palette/logic can be checked, but no window will appear.

## Requirements

- Python 3 with Tkinter (included with most Python installations) for the Turtle window.
- No third-party packages are needed for the default built-in palette.
- Optional: `colorgram.py` (see `requirements.txt`) only if you want to extract colours from your own image.
