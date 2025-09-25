"""
Simple Calculator
Author: Your Name
Description:
    This program prompts the user to enter two numbers
    and an arithmetic operation choice (+, -, *, /).
    It then performs the calculation and displays the result.
"""

def calculator():
    print("=== Simple Calculator ===")

    try:
        # Step 1: Input two numbers
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        # Step 2: Ask for operation choice
        print("\nChoose an operation: +, -, *, /")
        operation = input("Enter your choice: ")

        # Step 3: Perform the calculation
        if operation == '+':
            result = num1 + num2
            print(f"\nResult: {num1} + {num2} = {result}")

        elif operation == '-':
            result = num1 - num2
            print(f"\nResult: {num1} - {num2} = {result}")

        elif operation == '*':
            result = num1 * num2
            print(f"\nResult: {num1} * {num2} = {result}")

        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
                print(f"\nResult: {num1} / {num2} = {result}")
            else:
                print("\nError: Division by zero is not allowed!")

        else:
            print("\nError: Invalid operation! Please choose +, -, *, or /.")

    except ValueError:
        print("\nError: Invalid input! Please enter valid numbers.")

# Run the program
if __name__ == "__main__":
    calculator()
