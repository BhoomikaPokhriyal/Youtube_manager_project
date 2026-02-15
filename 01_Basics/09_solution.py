#reversing a string
str1 = input("Enter the string to be reversed : ")
temp_list = []
temp_str = ""
for i in str1:
  temp_list.append(i) # created a list of characters in sequence
x=len(temp_list)
for i in range(x):
  temp_str+=temp_list[x-1-i]

print(temp_str)