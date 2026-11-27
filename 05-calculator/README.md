# Calculator

## What It Does
A console calculator for `+`, `-`, `*`, and `/`. Each operation is a separate function stored in an `operations` dictionary and looked up by the symbol you pick. After each answer you can keep calculating with that result, start a new calculation (the program restarts itself by recursion), or quit. The calculator ASCII logo from `art.py` is shown at startup.

## How to Run
```bash
python3 main.py
```
Enter the first number, pick an operation symbol, enter the next number, then choose `y` to continue with the answer, `n` for a new calculation, or `q` to quit.

## Requirements
- Python 3
- No third-party packages are needed (only the standard library `os`), so there is no `requirements.txt`.
