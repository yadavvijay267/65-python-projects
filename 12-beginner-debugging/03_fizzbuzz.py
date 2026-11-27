"""Debugging exercise 3: FizzBuzz.

Original buggy code (from the course):

    for number in range(1, 101):
        if number % 3 == 0 or number % 5 == 0:
            print("FizzBuzz")
        if number % 3 == 0:
            print("Fizz")
        if number % 5 == 0:
            print("Buzz")
        else:
            print([number])

Bugs:
1. The FizzBuzz condition used `or` instead of `and`, so any number
   divisible by 3 OR 5 printed "FizzBuzz".
2. Separate `if` statements (instead of `elif`) meant a matching
   number printed several lines instead of one.
3. `print([number])` printed a list like [7] instead of the number 7.

Fix: use `and`, chain the tests with `elif`, and print the number itself.
"""


def fizzbuzz_value(number):
    if number % 3 == 0 and number % 5 == 0:  # FIX: `and`, not `or`
        return "FizzBuzz"
    elif number % 3 == 0:  # FIX: elif chain, not separate ifs
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else:
        return str(number)  # FIX: the number, not [number]


def fizzbuzz(up_to=100):
    return [fizzbuzz_value(n) for n in range(1, up_to + 1)]


if __name__ == "__main__":
    for line in fizzbuzz(100):
        print(line)
    assert fizzbuzz_value(15) == "FizzBuzz"
    assert fizzbuzz_value(3) == "Fizz"
    assert fizzbuzz_value(5) == "Buzz"
    assert fizzbuzz_value(7) == "7"
    print("Self-checks passed.")
