# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        return a / b
    if choice == "5":
        return a ** b
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)
    if choice == "8":
        return math.sin(math.radians(a))
    if choice == "9":
        return math.cos(math.radians(a))
    if choice == "10":
        return math.tan(math.radians(a))
    raise ValueError("Invalid operation.")

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Natural log  8.Sin  9.Cos  10.Tan  0.Exit")
    choice = input("Choose operation: ")

    if choice == "0":
        print("Calculator closed.")
        break

    try:
        if choice in ("1", "2", "3", "4", "5"):
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = calculate(choice, a, b)
            expression = f"{a} operation {b}"
        elif choice in ("6", "7", "8", "9", "10"):
            a = float(input("Enter number: "))
            result = calculate(choice, a)
            expression = f"Operation {choice} on {a}"
        else:
            raise ValueError("Please choose a valid menu option.")
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except Exception as error:
        print("Unexpected error:", error)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Audit status: Operation attempt completed.")

print("\n--- VALID CALCULATION HISTORY ---")
for item in history:
    print(item[0], "=", item[1])
