# Coffee Machine (OOP)

The object-oriented version of the coffee machine from Day 16 of "100 Days of Code: The Complete Python Pro Bootcamp". It behaves the same as the procedural version, but the work is split across classes.

## What it does

- `menu.py` — `MenuItem` models each drink (name, ingredients, cost) and `Menu` holds the latte, espresso and cappuccino, lists them, and finds a drink by name.
- `coffee_maker.py` — `CoffeeMaker` holds the water, milk and coffee resources, reports them, checks whether a drink can be made, and makes it by deducting the ingredients.
- `money_machine.py` — `MoneyMachine` processes quarters, dimes, nickels and pennies, gives change, refunds underpayment, and tracks profit.
- `main.py` — creates one object of each class and runs the prompt loop: order a drink, or type `report` for resources and money, or `off` to switch off.

## How to run

```bash
python3 main.py
```

## Requirements

- Python 3. No third-party packages are needed.
