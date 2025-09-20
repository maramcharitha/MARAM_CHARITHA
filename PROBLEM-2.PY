a = int(input("Enter a number: ")) # i given user input here and int convrts into integers because here we want a whole numbers.
num = 1 # here im intialized the variables that is num=1 becuase the first number is odd that is 1.
count = 0 #count=0 becuase it tracks how many numbers we have printed.
while count < a: # i used while loop to print the numbers.
    print(num, end="") # and here it prints the current numbers and end is used to prevent moving to the new line. and makes print all numbers on the same line.
    if count < a - 1: # used to print comma between numbers.
        print(", ", end="")
    num += 2 # move to the next odd number in series
    count += 1 # finally keeps track always how many numbers printed and once count equal to 1, the loop stops immedialty.
