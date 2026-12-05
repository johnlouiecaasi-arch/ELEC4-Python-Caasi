# Name: John Louie C. Caasi
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: November 22, 2026


# Function for calculating the factorial of a number
# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Function for finding the nth Fibonacci number
# Base cases: If n is 1, return 0. If n is 2, return 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 1:
        return 0

    if n == 2:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Function for calculating the sum from 1 to n
# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Function for searching a target value in a list
# Base case: If the list is empty, return False.
# Recursive call: Check the first item, then search the remaining list.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Function for displaying the program menu
def show_menu():
    print("\n===== RECURSION TOOLKIT =====")
    print("[1] Factorial")
    print("[2] Fibonacci")
    print("[3] Sum of Numbers")
    print("[4] Search in a List")
    print("[5] Exit")


# Main program
while True:
    show_menu()

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        print("\n===== FACTORIAL =====")

        try:
            number = int(input("Enter a non-negative integer: "))

            if number < 0:
                print("Invalid input! Please enter a non-negative integer.")
            else:
                result = factorial(number)
                print(f"Factorial of {number} is: {result}")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "2":
        print("\n===== FIBONACCI =====")

        try:
            number = int(input("Enter the number of Fibonacci terms: "))

            if number < 1:
                print("Invalid input! Please enter a number greater than zero.")
            else:
                # Generate the first n Fibonacci terms
                terms = [fibonacci(i) for i in range(1, number + 1)]

                print("Fibonacci Sequence:", terms)
                print(f"Fibonacci term {number}: {fibonacci(number)}")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "3":
        print("\n===== SUM OF NUMBERS =====")

        try:
            number = int(input("Enter a non-negative integer: "))

            if number < 0:
                print("Invalid input! Please enter a non-negative integer.")
            else:
                result = sum_numbers(number)
                print(f"Sum from 1 to {number}: {result}")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "4":
        print("\n===== SEARCH IN A LIST =====")

        # Accept list items separated by commas
        user_input = input("Enter list items separated by commas: ")

        items = [item.strip() for item in user_input.split(",")]

        target = input("Enter the value to search for: ").strip()

        result = search(items, target)

        if result:
            print(f"{target} was found in the list!")
        else:
            print(f"{target} was not found in the list.")

    elif choice == "5":
        print("\nThank you for using the Recursion Toolkit!")
        break

    else:
        print("Invalid choice! Please select from 1 to 5.")
