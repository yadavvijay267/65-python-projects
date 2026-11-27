"""Debugging exercise 1: Odd or Even.

Original buggy code (from the course):

    number = int(input("Which number do you want to check?"))
    if number % 2 = 0:
        print("This is an even number.")
    else:
        print("This is an odd number.")

Bug: `if number % 2 = 0:` used a single `=` (assignment) instead of
`==` (comparison), which is a SyntaxError.

Fix: use `==` to compare the remainder with 0.
"""


def odd_or_even(number):
    if number % 2 == 0:  # FIX: was `= 0`
        return "This is an even number."
    else:
        return "This is an odd number."


if __name__ == "__main__":
    number = int(input("Which number do you want to check? "))
    print(odd_or_even(number))
    # Quick self-checks:
    assert odd_or_even(4) == "This is an even number."
    assert odd_or_even(7) == "This is an odd number."
    print("Self-checks passed.")
