a = int(input("Enter a number: ")) # used to get the number from the user and int for confirming it is integer or not.because we have to count numbers right.
if a % 2 == 0: #checks the number is even or not, so if it is even then,
    n = a - 1 #we print one less than a .
else:
    n = a
num = 1 #here im intializing the variables num=1 and count=0
count = 0
while count < n: #using while loop to print the numbers.
    print(num, end="") # used to print current number.
    if count < n - 1: # uswd to addd comma.
        print(", ", end="")
    num += 2 #gives next odd number here.
    count += 1 #keeps tracking how many numbers have been printed.
