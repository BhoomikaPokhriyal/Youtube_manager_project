# function that greets the user and if no name given greets with the default name
def greetings(name = "user"): # by default it takes user and if value provided then it takes that.
    return "hello, "+name+" !"
print(greetings()) 