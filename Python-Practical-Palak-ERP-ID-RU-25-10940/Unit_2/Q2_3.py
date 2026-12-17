# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate():
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Logarithm  8.Sine  9.Cosine")
    choice = input("Choose operation: ")

    try:
        if choice in ("1", "2", "3", "4", "5"):
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
                expression = f"{a} + {b}"
            elif choice == "2":
                result = a - b
                expression = f"{a} - {b}"
            elif choice == "3":
                result = a * b
                expression = f"{a} * {b}"
            elif choice == "4":
                result = a / b
                expression = f"{a} / {b}"
            else:
                result = a ** b
                expression = f"{a} ** {b}"

        elif choice == "6":
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Cannot find real square root of a negative number.")
            result = math.sqrt(a)
            expression = f"sqrt({a})"

        elif choice == "7":
            a = float(input("Enter number (must be positive): "))
            result = math.log(a)
            expression = f"log({a})"

        elif choice in ("8", "9"):
            a = float(input("Enter angle in degrees: "))
            if choice == "8":
                result = math.sin(math.radians(a))
                expression = f"sin({a})"
            else:
                result = math.cos(math.radians(a))
                expression = f"cos({a})"
        else:
            print("Invalid operation.")
            return

    except ValueError as error:
        print("Input error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except (TypeError, Exception) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Audit status: Calculation attempt completed.")

while True:
    calculate()
    again = input("\nCalculate again? (y/n): ").lower()
    if again != "y":
        break

print("\nValid calculation history:")
for expression, result in history:
    print(expression, "=", result)
