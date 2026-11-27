import time
from functions import speed_calc_decorator, delay_decorator, logged_decorator

@speed_calc_decorator
def fast_function():
    for i in range(1000000): i*i

@speed_calc_decorator
def slow_function():
    for i in range(10000000): i*i

@delay_decorator(1)
def say_hello(name="World"):
    print(f"Hello, {name}!")

@logged_decorator
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!"); return name

if __name__=="__main__":
    print("== speed_calc_decorator ==")
    fast_function(); slow_function()
    print("\n== Advanced decorator with args: @delay_decorator(1) ==")
    say_hello("Clamor")
    print("\n== Advanced decorator example: @logged_decorator ==")
    greet("Angela", greeting="Hi")
