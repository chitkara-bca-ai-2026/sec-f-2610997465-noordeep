history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    return a % b

while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. View History")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "8":
        print("Program Ended")
        break

    if choice == "7":
        if len(history) == 0:
            print("No history available")
        else:
            for item in history:
                print(item)
        continue

    if choice in ["1", "2", "3", "4", "5", "6"]:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = add(a, b)
                text = f"{a} + {b} = {result}"

            elif choice == "2":
                result = subtract(a, b)
                text = f"{a} - {b} = {result}"

            elif choice == "3":
                result = multiply(a, b)
                text = f"{a} * {b} = {result}"

            elif choice == "4":
                if b == 0:
                    print("Cannot divide by zero")
                    continue
                result = divide(a, b)
                text = f"{a} / {b} = {result}"

            elif choice == "5":
                result = power(a, b)
                text = f"{a} ^ {b} = {result}"

            elif choice == "6":
                if b == 0:
                    print("Cannot perform modulus by zero")
                    continue
                result = modulus(a, b)
                text = f"{a} % {b} = {result}"

            print("Result:", result)
            history.append(text)

        except ValueError:
            print("Please enter valid numbers")

    else:
        print("Invalid Choice")