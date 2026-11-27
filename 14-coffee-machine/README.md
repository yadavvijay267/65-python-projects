# Coffee Machine

A procedural coffee machine simulation from Day 15 of "100 Days of Code: The Complete Python Pro Bootcamp".

## What it does

- Offers espresso ($1.50), latte ($2.50) and cappuccino ($3.00), each with its own water, milk and coffee requirements.
- Checks the machine has enough resources before taking payment, and names the ingredient that is short.
- Processes coins (quarters, dimes, nickels, pennies), gives change, refunds underpayment, and tracks profit.
- Deducts the ingredients when a drink is served.
- Special commands: `report` prints the remaining water, milk, coffee and money; `off` switches the machine off.

## How to run

```bash
python3 main.py
```

Example session: type `latte`, then enter coins (for example 10 quarters), and use `report` and `off` to check the machine and finish.

## Requirements

- Python 3. No third-party packages are needed.
