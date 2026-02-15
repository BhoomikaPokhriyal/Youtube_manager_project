#Leap year checker
#c-1 div by 4 but not 100 or div by 400
year = int(input("Enter the year to be checked: "))
if(year%400==0):
    print("Leap year")
elif(year%4==0 and year%100!=0):
    print("Leap year")
else:
    print("Not a leap year")