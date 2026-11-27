"""Beginner Debugging - run all the fixed exercises and their checks.

Each exercise also lives in its own file (01_*.py ... 04_*.py) with the
original buggy code, the bug, and the fix explained in its docstring.
This runner imports each fixed version and runs its self-checks.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(filename):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(filename[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    odd_even = load("01_odd_or_even.py")
    print("Odd/Even: 4 ->", odd_even.odd_or_even(4))
    print("Odd/Even: 7 ->", odd_even.odd_or_even(7))

    leap = load("02_leap_year.py")
    for year in (2000, 1900, 2024, 2023):
        print(f"Leap year: {year} -> {leap.is_leap(year)}")

    fizz = load("03_fizzbuzz.py")
    print("FizzBuzz 1-15:", ", ".join(fizz.fizzbuzz(15)))

    repro = load("04_describe_problem_and_reproduce.py")
    print("Reproduce fix:", repro.my_function())
    print("Dice roll:", repro.roll_dice())
    print("All exercises loaded and ran successfully.")


if __name__ == "__main__":
    main()
