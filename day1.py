a: int = int(input("Enter a first number: "))
b: int = int(input("Enter a second number: "))
operation = input("Enter an operation (+, -, *, /): ")

if operation == "+":
    print(a + b)
elif operation == "-":
    print(a - b)
elif operation == "*":
    print(a * b)
elif operation == "/":
    print(a / b)
else:
    print("Invalid operation")