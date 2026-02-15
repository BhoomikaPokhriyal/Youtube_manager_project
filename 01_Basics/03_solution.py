# Grade assignment on the basis of the marks range
# 90-100 (A) 80-89 (B) 70-79 (C) below 60 (F)
marks = int(input("Enter your marks : "))
grade = 'not valid marks'
if(marks>100 or marks<0): # this is avoid unwanted or false entries
 print(grade)
 exit() # to exit the program !! 
if(marks>=90):
    grade = 'A'
    print(grade)
elif(marks>=80):
    grade = 'B'
    print(grade)
elif(marks>=70):
    grade = 'C'
    print(grade)
elif(marks>=60):
    grade = 'D'
    print(grade)
else:
    grade= 'F'
    print(grade)