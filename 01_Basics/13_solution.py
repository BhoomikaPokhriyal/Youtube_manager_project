# prime number checker
number = int(input("Enter number: "))
for i in range(2,number):
    if(number%i==0):
        print("this is not a prime number")
        exit()
    else:
        continue
print("this is prime number")
