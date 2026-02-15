# list uniqueness checker
lst = [1,4,5,7,7,3]
for i in lst:
    if(lst.count(i)>1):
        print(i)
        break