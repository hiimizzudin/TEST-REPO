
name = input("Enter your name: ")

# Height input (float)
while True:
    try:
        height = float(input("Enter your height (in feet): "))
        if height > 0:
            break
        else:
            print("Height must be positive!")
    except ValueError:
        print("Please enter a valid number for height.")

# Age input (integer)
while True:
    try:
        age = int(input("Enter your age: "))
        if age > 0 and age < 500:
            break
        else:
            print("Age must be between 1 and 499!")
    except ValueError:
        print("Please enter a valid number for age.")

# Output
print(f"\nHello, {name}!")
print(f"You are {age} years old and {height} feet tall.")

# Enter your name: izz
# Enter your height (in feet): 12
# Enter your age: 21

# Hello, izz!
# You are 21 years old and 12.0 feet tall.
# PS C:\Users\izzud\Desktop\PYTHON_BOOTCAMP> 

# Take first number
num1 = float(input("Enter first number: "))

# Take second number
num2 = float(input("Enter second number: "))

# Take operation
operation = input("Enter operation (+, -, *, /): ")

# Perform calculation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operation!"

# Display result
print("Result:", result)
