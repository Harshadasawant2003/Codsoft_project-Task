# Simple Calculator

# Get numbers from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Show available operations
print("Select operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")


# Get operation from user
op = input("Enter your choice (1/2/3/4): ")

# Perform calculation
if op == '1':
    print("Result:", a + b)
elif op == '2':
    print("Result:", a - b)
elif op == '3':
    print("Result:", a * b)
elif op == '4':
    if b != 0:
        print("Result:", a / b)
    else:
        print("Error: Cannot divide by zero")
else:
    print("Invalid operation")
