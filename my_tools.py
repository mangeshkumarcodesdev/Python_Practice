# Topic 1 custom module: my_tools.py

def say_hello(name):
    return f"Hello, {name}! Welcome."

def double_number(n):
    return n * 2

# Topic 2: my_tools.py: our own module with small helper functions

def add(a, b):
    return a + b

def square(n):
    return n * n

# Function to check if a number is even (returns True or False)

def is_even(n):
    return n % 2 == 0

if __name__ == "__main__":
    print("my_tools is running directly")
