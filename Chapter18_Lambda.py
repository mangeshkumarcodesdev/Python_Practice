# Concept 1: use for parameter
def square(x):
    return x * x

print(square(5))

# Same thing as a lambda
square = lambda x: x * x
print(square(5))

duoble = lambda x: x * 2
print(duoble(5))

# Create a lambda function to calculate the cube
cube = lambda x: x * x * x

# Call the function with 3
print(cube(3))

# Concept 2: Lambda with Multiple Parameters
# Create a lambda function to add two numbers
add = lambda a, b: a + b

# call the function with two arguments
print(add(10, 20))

# Create a lambda function to multiply two numbers
multiply = lambda a, b: a * b

# call the function with two arguments
print(multiply(6, 4))

check = lambda n: "Even" if n % 2 == 0 else "odd"
print(check(7))

# Shorted with lambda
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=lambda w: len(w)))

# map and filter with lambda
nums = [1, 2, 3, 4]
print(list(map(lambda n: n* 2, nums)))
print(list(filter(lambda n: n % 2 == 0, nums)))


# Q3... Create an anonymous function using 'lambda' and assign it to variable
square = lambda x: x * x

# Invoke the lambda function argument 6
print(square(6))


# Q6... First Method: Lambda function that returns "Even" if number is divisible by 2, else "Odd"
check = lambda n: "Even" if n % 2 == 0 else "Odd"

# Test the lambda with different numbers
print(check(10))
print(check(7))
print(check(0))
print(check(-3))

# Q6... Second Method: Alternative
is_even = lambda n: n % 2 == 0

print(is_even(4))
print(is_even(9))


    
# Q9... 1. Sort by length using Lambda
fruits = ["banana", "kiwi", "apple", "fig"]

# Sort the list by string length (shortest first) using lambda as key
sorted_fruits = sorted(fruits, key=lambda x: len(x))

# in-place sort
fruits.sort(key=lambda x: len(x))

print(sorted_fruits)
print(fruits)

# Q9... 2. Filter Even Numbers using filter + lambda
numbers = [1, 2, 3, 4, 5, 6]

# Keep only numbers where remainder after dividing by 2 is 0 (i.e., even)
evens = list(filter(lambda x: x % 2 == 0, numbers))

print(evens)
