"""Coffee Machine (OOP version).

The Day 16 version of the coffee machine, rebuilt with classes:
Menu / MenuItem (menu.py), CoffeeMaker (coffee_maker.py) and
MoneyMachine (money_machine.py). main.py wires them together.
"""
from coffee_maker import CoffeeMaker
from menu import Menu
from money_machine import MoneyMachine


def main():
    money_machine = MoneyMachine()
    coffee_maker = CoffeeMaker()
    menu = Menu()

    is_on = True
    while is_on:
        options = menu.get_items()
        choice = input(f"What would you like? ({options}): ").lower()
        if choice == "off":
            is_on = False
        elif choice == "report":
            coffee_maker.report()
            money_machine.report()
        else:
            drink = menu.find_drink(choice)
            if drink is not None:
                if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                    coffee_maker.make_coffee(drink)


if __name__ == "__main__":
    main()
