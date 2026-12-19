# Interactive Calculator and Unit Converter

CONVERSION = {
    "km": 0.621371,
    "kg": 2.20462
}


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Enter a number.")


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


def km_to_miles(km):
    return km * CONVERSION["km"]


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def kg_to_pounds(kg):
    return kg * CONVERSION["kg"]


def main():

    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. KM to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. KG to Pounds")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "8":
            print("Thank you for using Calculator!")
            break

        elif choice in ["1", "2", "3", "4"]:
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", subtract(a, b))
            elif choice == "3":
                print("Result:", multiply(a, b))
            else:
                print("Result:", divide(a, b))

        elif choice == "5":
            km = read_number("Enter kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "6":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))

        elif choice == "7":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        else:
            print("Invalid choice! Select 1 to 8.")


if __name__ == "__main__":
    main()