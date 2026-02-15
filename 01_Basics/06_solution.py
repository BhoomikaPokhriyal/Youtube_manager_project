#counting of positive and negative numbers
list1 = [2,5,7,5,-3,-7,6,-32]
countpos = 0
countneg = 0
for i in list1:
    if(i>0):
        countpos+=1
    else:
        countneg+=1

print("No of positive numbers ",countpos,"\n Number of negative  numbers are ",countneg)