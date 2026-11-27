"""Percentage Calculator - simple console calculator, beginner style."""


def find_percentage():
    print("\n--- Find X% of Y ---")
    percent = float(input("Enter the percentage (X): "))
    total = float(input("Enter the total value (Y): "))
    result = (percent / 100) * total
    print(f"{percent}% of {total} = {result}")


def percentage_of_total():
    print("\n--- What percentage is X of Y? ---")
    part = float(input("Enter the part (X): "))
    total = float(input("Enter the total (Y): "))
    if total == 0:
        print("Total cannot be zero.")
        return
    result = (part / total) * 100
    print(f"{part} is {result:.2f}% of {total}")


def percentage_change():
    print("\n--- Percentage Change ---")
    old = float(input("Enter the old value: "))
    new = float(input("Enter the new value: "))
    if old == 0:
        print("Old value cannot be zero.")
        return
    change = ((new - old) / old) * 100
    direction = "increase" if change >= 0 else "decrease"
    print(f"Change from {old} to {new} is a {abs(change):.2f}% {direction}.")


def reverse_percentage():
    print("\n--- Reverse Percentage (find the original) ---")
    final = float(input("Enter the final value after the percentage was applied: "))
    percent = float(input("Enter the percentage that was applied: "))
    if percent == -100:
        print("Percentage cannot be -100.")
        return
    original = final / (1 + percent / 100)
    print(f"Original value before {percent}% was applied: {original:.2f}")


def main():
    print("Welcome to the Percentage Calculator!")
    while True:
        print("\nChoose an option:")
        print("1. Find X% of Y")
        print("2. What percentage is X of Y?")
        print("3. Percentage change")
        print("4. Reverse percentage")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()
        try:
            if choice == "1":
                find_percentage()
            elif choice == "2":
                percentage_of_total()
            elif choice == "3":
                percentage_change()
            elif choice == "4":
                reverse_percentage()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, please enter 1-5.")
        except ValueError:
            print("Invalid input, please enter numbers only.")


if __name__ == "__main__":
    main()
