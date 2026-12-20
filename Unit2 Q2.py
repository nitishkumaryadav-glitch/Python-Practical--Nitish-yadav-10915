import math

history = []

class NegativeSqrtError(Exception):
    pass

def calculator():
    try:
        a = float(input("Enter first number: "))
        op = input("Enter operator (+,-,,/,*,sqrt,log,sin,cos): ")

        if op == "sqrt":
            if a < 0:
                raise NegativeSqrtError("Negative square root!")
            result = math.sqrt(a)

        elif op == "log":
            result = math.log(a)

        elif op == "sin":
            result = math.sin(math.radians(a))

        elif op == "cos":
            result = math.cos(math.radians(a))

        else:
            b = float(input("Enter second number: "))

            if op == "+":
                result = a+b
            elif op == "-":
                result = a-b
            elif op == "*":
                result = a*b
            elif op == "/":
                result = a/b
            elif op == "**":
                result = a**b
            else:
                print("Invalid operator")
                return

        history.append((a, op, result))
        print("Result:", result)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError:
        print("Invalid input")

    except OverflowError:
        print("Result is too large")

    except NegativeSqrtError as e:
        print(e)

    except Exception as e:
        print("Error:", e)

    finally:
        print("Calculation completed")

while True:
    calculator()

    choice = input("\nContinue? (y/n): ")
    if choice.lower() != "y":
        break

print("\nCalculation History:")
for item in history:
    print(item)