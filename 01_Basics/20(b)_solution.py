# method - 2
def sum_of_all(*args):  #since i dont know know many parameters i am going to pass 
    print(*args)
    print(args) # args is tuple therefore instead of using  sum() we can run a for loop.
    return sum(args) # sum()

print(sum_of_all(1,23,4))
print(sum_of_all(3,5,2))