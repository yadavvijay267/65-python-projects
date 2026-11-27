# Computation with NumPy

## What it does
A complete set of NumPy exercises in the course's style: creating arrays (`array`, `zeros`, `ones`, `arange`, `linspace`, identity and random arrays), arithmetic and matrix operations, indexing, slicing and boolean filtering, broadcasting (applying a per-column discount and a per-row offset to a price matrix), and treating an image as a NumPy array — generating a small gradient image, inspecting its pixels, converting it to greyscale, flipping it, and saving/loading the raw array as a `.npy` file.

## How to run
```bash
pip install -r requirements.txt
python main.py
```
Results print to the terminal; the generated images and the `.npy` array are written to `output/`.

## Requirements
Python 3.9+, numpy and Pillow (see `requirements.txt`).

## Dataset
No external dataset is needed: the image-array section generates its sample image in code and saves it as `output/generated_image.png` plus `output/image_array.npy`. To experiment further, load any real photo with PIL (`Image.open(...)`) and convert it with `np.array(...)` — the same operations in the script apply.
