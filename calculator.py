"""
Q1. Simple Calculator
A menu-driven calculator using separate functions for each operation.
"""

def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient, or None if division by zero is attempted."""
    if b == 0:
        return None
    return a / b


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    while True:
        print("\n===== SIMPLE CALCULATOR =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please select a number from 1 to 5.")
            continue

        first = get_number("Enter the first number: ")
        second = get_number("Enter the second number: ")

        if choice == "1":
            result = add(first, second)
            print("Result:", result)
        elif choice == "2":
            result = subtract(first, second)
            print("Result:", result)
        elif choice == "3":
            result = multiply(first, second)
            print("Result:", result)
        elif choice == "4":
            result = divide(first, second)
            if result is None:
                print("Error: Division by zero is not allowed.")
            else:
                print("Result:", result)


if __name__ == "__main__":
    main()

# The End
