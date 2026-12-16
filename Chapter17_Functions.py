# 1. Define the function once
def greet():
    print("Namaste!")

# Call it as many times as you want
greet()
greet()

# 2. Define a function
def greet():
    print("Hello, Python!")

# Call the function multiple times
greet()
greet()
greet()

# 3. Define a function
def welcome():       # Function Definition
    print("Welcome to Python")

# Call the function
welcome()            # Code Execution - print("Welcome to Python")

# 5. Define a function
def hello():
    print("Hello")

# Define another function
def bye():
    print("Gooboy")

# Call only the second function
bye()

# 6. Define a function
def test():
    print("Python")
    print("Function")

# Call the function twice
test()
test()

# 7. define a function
def greet(name, city):
    print("Hello", name)
    print("Your city is", city)

greet("Mangesh", "Azamgath")
# Topic 2. Parameters and Arguments
# Define a function with two parameters
def add(a, b):
    print(a + b)

# Call the function with two arguments
add(10, 20)

# 1. Define a function with two parameters
def greet(name):           # name is a parameter
    print("Hello,", name)

# Call the function with two arguments
greet("Mangesh")           # "Mangesh" is an argument
greet("Amit")

# 2. Define the function with two parameters
def multiply(a, b):
    print(a + b)

# call the function
multiply(7, 5)

# 3. Define the function with two parameters
def divide(x, y):
    print(x / y)

divide(20, 4)

# topic 3. return Statement
# Define a function
def add(a, b):
    return a + b

# call the function
result = add(10, 20)
print(result)

# Define a function
def test():
    return 50

result = test()
print(result)

def test():
    print(50)
    return 100

result = test()
print(result)
def add(a, b):
    return a + b

result = add(3, 4)
print(result)
print(add(10, 5) * 2)     # 30, the returned value can be used further

def divide(x, y):
    print(x / y)

divide(20, 4)
# 3. print and return in different
def show(x):
    print(x)                 # only show on screen

r = show(5)
print(r)                    # None, because nothing was returned

# 4. Default value
def power(base, exp=2):     # exp is 2 unless you give another value
    return base ** exp

print(power(5))
print(power(2, 3))
print(power(exp=3, base=2))  # 8, using names, order does not matter

# 5. Two value return
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 1, 9])
print(low, high)

# 5. Variable of scope
# Structure 1: Local Variable Example
x = 10
def change():
    x = 5            # a new local x, only inside the function
    print(x)

change()
print(x)             # 10, the outside x is untouched

# Structure 2: Local Variable Example
def my_room():
    # This variable is local to my_room()
    glass = "Water"
    print("Inside function:", glass)

my_room()

# trying to use it outside will cause an error
# print(glass) # NameError: name 'glass' is not defined

# Structure 3: Reading a global Variable
# Define outside (Global)
tax_rate = 18

def show_tax(price):
    # Reading global variable inside function
    total = price + (price * tax_rate / 100)
    print("Total price with tax:", total)

show_tax(100)

# Structure 4: Modifying a Global Variable
# Global variable
score = 0
def add_points():
    # Tell Python to use the global variable 'score'
    global score
    score = score + 10
    print("Inside function, score is:", score)

add_points()
print("Outside function, score is:", score)

# Strcture 5:... Global Variable
balance = 100
def deposite(amount):
    global balance
    balance = balance + amount

deposite(500)
print("New Balance:", balance)

# 6. Using an if statement and a loop inside a function
def is_even(n):
    return n % 2 == 0

print(is_even(14))         # True

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))
# Concept 1:.. Syntax of def and Structure
# Function Definition (Define a basic Function)
def say_hello():
    print("Hello! Welcome to Python.")

# Call the function
say_hello()
say_hello()

# Define a function with one parameter
def greet_user(name):
    print("Hello,", name, "! How are you?")

# Call the function with one argument
greet_user("Mangesh")
greet_user("Rahul")

# Define a function that returns a value with two parameter
def add_number(a, b):
    total = a + b
    return total

# Store the returned value in a variable
my_result = add_number(10, 5)
print("The sum is:", my_result)
# Concept 1: Default Parameter Example
# 'name' has a default value of "Guest"
def greet(name="Guest"):
    print("Hello,", name)

# Calling without argument (uses default)
greet()

# Calling with argument (overrides default)
greet("Mangesh")

# Concept 2: Keyword Arguments Example
def student_info(name, city):
    print("Name:", name, "|City:", city)

# Normal call (order matters)
student_info("Mangesh", "Azamgarh")

# Key call (order does not matter because names are specified)
student_info(city="Azamgarh", name="Mangesh")

# Concept 3:...
def order_pizza(size="Medium", topping="Cheese"):
    print(f"Order: {size} pizza with {topping}")

# Normal call (uses default values)
order_pizza()

# Key call (order does not matter because names are specified)
order_pizza(topping="Paneer", size="Large")

# Concept 4: *args Example
# Collects any number of positional arguments into a tuple
def sum_all(*numbers):
    print("Received numbers as a tuple:", numbers)

    total = 0
    for n in numbers:
        total = total + n
    return total

# calling with differnt number of arguments
print("sum 1:", sum_all(5, 10))
print("Sum 2:", sum_all(1, 2, 3, 4, 5))

# concept 5: **kwargs Example
# Collects any number of keyword arguments into a dictionary
def student_profile(**details):
    print("Received details as a dectionary:", details)

    for key, value in details.items():
        print(f"{key}: {value}")

# calling with different keyword arguments
student_profile(name="Mangesh", age=22)
print("---")
student_profile(name="Rahul", city="Azamgarh", course="Python")

# Concept 6: Combining all three
def make_bill(customer_name, *items, **extra_charges):
    print("Customer:", customer_name)
    print("Items:", items)
    print("Extra charges:", extra_charges)

make_bill("Mangesh", "Pizza", "Burger", delivery_fee=50, tax=18)

# Q1:... *args Task - Multiply all given numbers 
def multiply_all(*nums):
    """Multiplies all given numbers and returns the result."""  # Docstring
    result = 1
    for n in nums:
        result = result * n  # Multiply each number with result
    return result

# Test the function
print("Product 1:", multiply_all(2, 3, 4))
print("Product 2:", multiply_all(5, 6))

# Q2:... **kmargs Task - Display all keyword settings
def show_settings(**options):
    """"Prints all given setting as key-value pairs."""        # Docstring
    for key, value in options.items():
        print(f"Setting -> {key} = {value}")

# Test the function
show_settings(theme="dark", font_size=14)

# Q1:... Define a basic function that prints 'Star' and 'Exit'
def show_menu():
    print("Start")
    print("Exit")
    
show_menu()

# Q2:... Define a function with one parameter
def welcome(city):
    print("Welcome to", city)

# Call the function directly (since it only prints)
welcome("Azamgarh")

# Q3:... Define a function that returns a value with one parameter
def square(number):
    total = number * number
    return total

# store the returned value in a variable
my_store_value = square(5)
print("Result:", my_store_value)

# Q4:... Define a function
def greet(name):
    print("Hello", name)

greet("Mangesh")
greet("Rahul")

# Q5:... Define a function
def add(a, b):
    return a + b
# call the function and print the result
result = add(10, 20)
print(result)

# Q4:... Is_even(n)
def is_even(n):
    # Return True if n is divisible by 2 with no remainder, otherwise False
    return n % 2 == 0

# Test the function with 14 and 7
print(is_even(14))       # Expected output: True
print(is_even(7))        # Expected output: False

# Q5:... power(base, exp=2)
def power(base, exp=2):
    # Raise base to the power of exp (defaults to 2)
    return base ** exp

# Run with default exponent(exp=2 -> 5 ** 2)
print(power(5))

# Run with custom exponent (exp=3 -> 2 ** 3)
print(power(2, 3))

# Q7:... factorial(n)
def factorial(n):
    # Start result with 1 (multiplying by 0 would always give 0)
    result = 1

    # Loop from 1 to n (n + 1 is used range stops one number before)
    for i in range(1, n + 1):
        result = result * i
        
    return result

# Test the function with 5
print(factorial(5))
print(factorial(3))
# Q8:...
def sum_avg(nums):
    # Return 0, 0 if the list is empty to avoid division by zero error
    if not nums:
        return 0, 0

    # Calculate total sum and average
    total = sum(nums)
    average = total / len(nums)

    # Return both value separated by a comma
    return total, average

# Sample list of numbers
numbers = [10, 20, 30, 40]

# Unpacking: storing the two returned value into two separate variables
list_sum, list_avg = sum_avg(numbers)

# Print both values
print("Sum:", list_sum)
print("Average:", list_avg)

# Q9:... Define a function named 'multiply' with one required parameter (a)
# and one default parameter (b=10)
def multiply(a, b=10):
    # Multiply a and b, then send the result back
    return a * b

# Call 1: Only 'a' is provided, so 'b' uses its default variable value of 10
result1 = multiply(5)
print(result1)

# call 2: Both 'a' and 'b' are provided, so 2 overrides the default value 10
result2 = multiply(5, 2)
print(result2)

# Q10... Define  a function named min_max that takes a list of numbers as input
def min_max(nums):
    # Return the smallest and largest numbers together as a tuple
    return min(nums), max(nums)

# Call the function with [4, 1, 9] and unpack the two returned value
low, high = min_max([4, 1, 9])

# Print the unpacked value
print("Low:", low)
print("High:", high)

