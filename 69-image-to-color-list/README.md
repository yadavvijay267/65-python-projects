# Image to Color List

Extracts the top 10 colours from an image using Pillow's quantization (median-cut), and prints each colour as RGB, hex, and pixel count — handy for building a colour palette from a photo or design. A colourful sample image is included so it runs immediately.

## How to Run

```bash
pip install -r requirements.txt
python3 make_sample.py   # only if sample_image.png is missing
python3 main.py          # uses sample_image.png
python3 main.py path/to/your_image.jpg
```

## Requirements

Python 3.8+ and Pillow (see requirements.txt).
