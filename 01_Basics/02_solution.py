#Movie ticket pricing on the basis and age and the day
age=int(input("Enter your age: "))
Day=input("Mention day: ")
if(age>=18):
    if(Day.upper()=="WEDNESDAY"):
        print("MOVIE TICKET PRICE : $10 ")
    else:
        print("MOVIE TICKET PRICE : $12 ") 
else:
    if(Day.upper()=="WEDNESDAY"):
        print("MOVIE TICKET PRICE : $6 ")
    else:
        print("MOVIE TICKET PRICE : $8")  