# Beginner Debugging

The debugging exercises from Day 13 of "100 Days of Code: The Complete Python Pro Bootcamp", with each bug found, explained, and fixed.

## What it does

Each exercise is a small file containing the original buggy code in its docstring, an explanation of the bug, and the corrected working version with self-checks:

- `01_odd_or_even.py` — Bug: `if number % 2 = 0:` used assignment (`=`) instead of comparison (`==`), a SyntaxError. Fix: use `==`.
- `02_leap_year.py` — Bug: the year from `input()` was a string, so the `%` arithmetic failed with a TypeError. Fix: wrap the input in `int(...)`.
- `03_fizzbuzz.py` — Bugs: the FizzBuzz test used `or` instead of `and`; separate `if` statements printed multiple lines per number instead of using `elif`; and `print([number])` printed a list. Fixes: `and`, an `if/elif/else` chain, and printing the number itself.
- `04_describe_problem_and_reproduce.py` — Bugs: `range(1, 20)` never reaches 20, so the message never prints (fix: `range(1, 21)`); and `random.randint(1, 6)` used as a list index can be 6, out of range for indexes 0–5 (fix: `randint(0, 5)`).

`main.py` loads all four fixed exercises, prints sample results, and confirms they run.

The debugging process practised here is the course's: describe the problem, reproduce the bug, play computer (read the code line by line), fix the errors, watch for red underlines and error messages, use `print()` to expose values, and use a debugger.

## How to run

```bash
python3 main.py          # run everything
python3 01_odd_or_even.py
python3 02_leap_year.py
python3 03_fizzbuzz.py
python3 04_describe_problem_and_reproduce.py
```

## Requirements

- Python 3. No third-party packages are needed.
