# Write a function that greets a user. If no name is provided, it should greet with a default name.

def greet(name= "xyz"):
    return "Hello," + name + "!"


print(greet("Raj"))
print(greet())
