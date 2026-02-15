# fucntion that accepts multiple arguments but returns the sum of all args
# method - 1 by array methods
def sum_of_all(): 
    arr1 = []
    sum = 0
    while True:
        number = int(input("Enter the number: "))
        arr1.append(number)
        choice = input("do you want to continue (Y/N): ")
        if choice.lower()=="y":
            pass
        else:
            break
    for i in arr1:
        sum+=i
    return sum

print(sum_of_all())





    
