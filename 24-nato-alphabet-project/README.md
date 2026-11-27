# NATO Alphabet Project

## What It Does
Converts any word you enter into the NATO phonetic alphabet — for example, `Tom` becomes `['Tango', 'Oscar', 'Mike']`. The letter-to-code mapping is loaded from `nato_phonetic_alphabet.csv` with pandas and a dictionary comprehension. If you enter numbers or symbols, the program tells you only letters are allowed and asks again.

## How to Run
```
pip install -r requirements.txt
python main.py
```
Type a word at the prompt and press Enter.

## Requirements
- Python 3.x
- pandas (see `requirements.txt`)
