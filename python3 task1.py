def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero."

def main():
    print("Simple Calculator")
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = input("Enter choice (1/2/3/4/5): ").strip()
        if choice == '5':
            print("Exiting...")
            break
        if choice in ['1', '2', '3', '4']:
            try:
                a = float(input("Enter first number: ").strip())
                b = float(input("Enter second number: ").strip())
            except ValueError:
                print("Invalid input. Please enter numbers.")
                continue
            if choice == '1':
                print(f"{a} + {b} = {add(a, b)}")
            elif choice == '2':
                print(f"{a} - {b} = {subtract(a, b)}")
            elif choice == '3':
                print(f"{a} * {b} = {multiply(a, b)}")
            elif choice == '4':
                print(f"{a} / {b} = {divide(a, b)}")
        else:
            print("Invalid choice. Please choose a valid operation.")

if __name__ == "__main__":
    main()
