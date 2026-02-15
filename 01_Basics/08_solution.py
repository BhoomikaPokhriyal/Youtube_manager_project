# printing multiplication but skipping 5th iteration
for i in range(1,11):
    if(i==5):
        continue
    else:
        print("2x",i,"=",2*i,end="\n")