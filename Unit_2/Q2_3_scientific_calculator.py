# Name: Daniya Yadav
# Roll Number: RU-25-10441

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate():
    print("\\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power")
    print("6 Square root 7 Log 8 Sine 9 Cosine 10 Tangent")
    choice = input("Operation: ")
    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a, b = float(input("First number: ")), float(input("Second number: "))
            if choice == "1": result, expression = a + b, f"{a} + {b}"
            elif choice == "2": result, expression = a - b, f"{a} - {b}"
            elif choice == "3": result, expression = a * b, f"{a} * {b}"
            elif choice == "4": result, expression = a / b, f"{a} / {b}"
            else: result, expression = a ** b, f"{a} ** {b}"
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
            result, expression = math.sqrt(a), f"sqrt({a})"
        elif choice == "7":
            a = float(input("Number (greater than zero): "))
            result, expression = math.log(a), f"log({a})"
        elif choice in {"8", "9", "10"}:
            a = math.radians(float(input("Angle in degrees: ")))
            if choice == "8": result, expression = math.sin(a), "sin(angle)"
            elif choice == "9": result, expression = math.cos(a), "cos(angle)"
            else: result, expression = math.tan(a), "tan(angle)"
        else:
            print("Invalid operation.")
            return
    except ValueError as error:
        print("Input error:", error)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result is too large.")
    except NegativeSqrtError as error:
        print("Math error:", error)
    except (ValueError, TypeError) as error:
        print("Math domain/input error:", error)
    else:
        if not math.isfinite(result):
            print("Error: result is not finite.")
        else:
            print("Result:", result)
            history.append((expression, result))
    finally:
        print("Audit: calculation attempt completed.")

def main():
    while True:
        print("\\n1 Calculate 2 Show history 0 Exit")
        choice = input("Choice: ")
        if choice == "1":
            calculate()
        elif choice == "2":
            for item in history: print(item[0], "=", item[1])
            if not history: print("No successful calculations.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
