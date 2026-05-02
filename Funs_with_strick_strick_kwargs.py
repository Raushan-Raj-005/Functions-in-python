# Create a function that accepts any number of keyword arguments and prints them in the format key: value.

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        
print_kwargs(name = "Raj")
print_kwargs(name = "Raushan", address = "Nalanda")
print_kwargs(name = "Singh", address = "Bihar", email = "raj123@gmail.com")
