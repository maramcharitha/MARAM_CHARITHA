numbers = [1,2,8,9,12,46,76,82,15,20,30] #here there is no user input, i have created list of numbers.
result = {} # next created an empty dictionaru because to store results.
for i in range(1, 10): # i gave loop whoch runs through 1 to 9 numbers. and we want check divisibility from 1 to 9.
    count = 0 # i used count fir keep tracking how many numbers in the list are divisible by i.
    for num in numbers: #checks each number in the list.
        if num % i == 0: # if number is divisble by i then we can increase count here.
            count += 1
    result[i] = count # stores the couunt in dictionary. above we creaed empty dictionary as you see.so it is like calling result and telling result that to store the count.
print(result) #used to print final resULT.
