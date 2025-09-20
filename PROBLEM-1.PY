a = float(input("Enter first number: ")) # here i have taken user input and float converts input to a decimal so the calculator can handle the any numbers like 2.9,3.9 etc..
b = float(input("Enter second number: "))
op = input("Enter operation (add/sub/mul/div): ") # here it asks user to select the operation you want like mul,div,add and sub
# I TOOK IF-ELIF-ELSE OPERATION TO PERFORM THE OPERATIONS
if op == "add":  # here it adds two number
    print(a + b)
elif op == "sub": # it subracts two numbers and also the reason i took if-elif-else is by using ELIF i can write multiple number of statements and operation.
    print(a - b)
elif op == "mul": # it multipilies two numbers.
    print(a * b)
elif op == "div": # it checks if b is 0 to avoid dividing by zero to check safety and it divides a/b.
    if b != 0:
        print(a / b)
    else:
        print("Division not possible") 
else:
    print("Invalid operation")# so i else i wrote like if user types something else which is not in conditions given then it prints "INVALID OPERATION"
