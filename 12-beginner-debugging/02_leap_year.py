"""Debugging exercise 2: Leap Year.

Original buggy code (from the course):

    year = input("Which year do you want to check?")
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                print("Leap year.")
            else:
                print("Not leap year.")
        else:
            print("Leap year.")
    else:
        print("Not leap year.")

Bug: `year` came from input() as a string, so `year % 4` raised
TypeError: not all arguments converted during string formatting
(in effect, % on a string does not do arithmetic).

Fix: convert the input with int(...) before doing the maths.
"""


def is_leap(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False


if __name__ == "__main__":
    year = int(input("Which year do you want to check? "))  # FIX: int(...)
    if is_leap(year):
        print("Leap year.")
    else:
        print("Not leap year.")
    assert is_leap(2000) is True
    assert is_leap(1900) is False
    assert is_leap(2024) is True
    assert is_leap(2023) is False
    print("Self-checks passed.")
