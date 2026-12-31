"""Command-line calculator with recoverable input errors."""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "It's not possible to divide by zero"
    return a / b


def power(a, b):
    return a ** b


def mod(a, b):
    if b == 0:
        return "It's not possible to divide by zero"
    return a % b


def int_div(a, b):
    if b == 0:
        return "It's not possible to divide by zero"
    return a // b


def sqrt(a):
    if a < 0:
        return "The square root of a negative number does not exist."
    return math.sqrt(a)


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "^": power,
    "%": mod,
    "//": int_div,
}


def main():
    print("Simple Calculator")
    print("Operations: +, -, *, /, ^, %, //, sqrt")

    try:
        operation = input("Enter your operation: ").strip()
        if operation == "sqrt":
            result = sqrt(float(input("Enter your number: ")))
        elif operation in OPERATIONS:
            a = float(input("Enter your first number: "))
            b = float(input("Enter your second number: "))
            result = OPERATIONS[operation](a, b)
        else:
            print("Unknown operation.")
            return
        print("Answer:", result)
    except ValueError:
        print("Invalid numeric input.")
    except ArithmeticError:
        print("This calculation cannot be performed.")
    except (EOFError, KeyboardInterrupt):
        print("\nCalculation cancelled.")


if __name__ == "__main__":
    main()
