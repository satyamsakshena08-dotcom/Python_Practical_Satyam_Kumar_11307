# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, x, y=None):
    if choice == "1": return x + y
    if choice == "2": return x - y
    if choice == "3": return x * y
    if choice == "4": return x / y
    if choice == "5": return x ** y
    if choice == "6":
        if x < 0: raise NegativeSqrtError("Square root of a negative number is not allowed.")
        return math.sqrt(x)
    if choice == "7":
        if x <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(x)
    if choice == "8": return math.sin(math.radians(x))
    if choice == "9": return math.cos(math.radians(x))
    raise ValueError("Invalid operation.")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Log 8.Sin 9.Cos 0.Exit")
    choice = input("Choose: ")
    if choice == "0":
        break
    try:
        x = float(input("Enter first number: "))
        y = None
        if choice in ("1", "2", "3", "4", "5"):
            y = float(input("Enter second number: "))
        result = calculate(choice, x, y)
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Number is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((choice, x, y, result))
    finally:
        print("Audit: calculation attempt completed.")

print("\nValid calculation history:")
for record in history:
    print(record)
