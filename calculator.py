x = float(input("What's the first number? "))
y = float(input("What's the second number? "))
z = input("What operation would you like to perform? (+, -, *, /) ")

if z == "+":
    result = x + y
elif z == "-":
    result = x - y
elif z == "*":
    result = x * y
elif z == "/":
    if y != 0:
        result = x / y
    else:
        result = "Error: Division by zero is not allowed."
else:
    result = "Error: Invalid operation."

if isinstance(result, str):
    print(result)
else:
    print(f"{x} {z} {y} = {result}")
