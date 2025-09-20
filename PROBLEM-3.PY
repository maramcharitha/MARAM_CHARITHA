a = int(input("Enter a number: "))
if a % 2 == 0:
    n = a - 1
else:
    n = a
num = 1
count = 0
while count < n:
    print(num, end="")
    if count < n - 1:
        print(", ", end="")
    num += 2
    count += 1
