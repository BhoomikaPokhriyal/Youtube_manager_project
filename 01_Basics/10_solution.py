# find the first non repeated characters #tweeter
word = "tweeter"
for i in word:
    if word.count(i)==1:
        print(i)
        break 