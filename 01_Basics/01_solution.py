# classification of people on the basis of their age groups
age = int(input("Enter your age: "))
if(age<13):
    print("Your belong to category child")
elif(13<=age<19):
    print("Your belong to category teenager")
elif(20<=age<59):
    print("Your belong to category Adult")
elif(age>=60):
    print("Your belong to category Senior")
