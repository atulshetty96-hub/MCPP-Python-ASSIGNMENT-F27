"""
Q3. Main program
Imports mymath and calls its functions based on the user's choice.
"""

import mymath


def get_integer(prompt):
    """Keep asking until the user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    while True:
        print("\n===== MY MATH MODULE =====")
        print("1. Find factorial")
        print("2. Check prime number")
        print("3. Reverse a number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Exiting the program. Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select a number from 1 to 4.")
            continue

        number = get_integer("Enter an integer: ")

        try:
            if choice == "1":
                print("Factorial:", mymath.factorial(number))
            elif choice == "2":
                if mymath.is_prime(number):
                    print(number, "is a prime number.")
                else:
                    print(number, "is not a prime number.")
            elif choice == "3":
                print("Reversed number:", mymath.reverse_number(number))
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()

# The End
