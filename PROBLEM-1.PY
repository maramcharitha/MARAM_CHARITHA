a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operation (add/sub/mul/div): ")

if op == "add":
    print(a + b)
elif op == "sub":
    print(a - b)
elif op == "mul":
    print(a * b)
elif op == "div":
    if b != 0:
        print(a / b)
    else:
        print("Division not possible")
else:
    print("Invalid operation")
