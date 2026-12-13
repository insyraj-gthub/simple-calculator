"""A simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("Simple Calculator")
    print("Operations: +  -  *  /")
    print("Type 'q' at the operator prompt to quit.\n")

    while True:
        operator = input("Operator (+, -, *, /) or q to quit: ").strip().lower()
        if operator == "q":
            print("Goodbye!")
            break
        if operator not in OPERATIONS:
            print("Invalid operator. Try again.\n")
            continue

        a = get_number("First number: ")
        b = get_number("Second number: ")

        try:
            result = OPERATIONS[operator](a, b)
            print(f"Result: {a:g} {operator} {b:g} = {result:g}\n")
        except ZeroDivisionError as error:
            print(f"Error: {error}\n")


if __name__ == "__main__":
    main()
