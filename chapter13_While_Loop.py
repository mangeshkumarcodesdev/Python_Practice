# Print numbers from 1 to 5
# 1. START: set the starting value
count = 1

# 2. CONDITION: loop runs while this is True
while count <= 5:
    # 3. BODY: the work to repeat
    print(count)
    # 4. UPDATE: move towards the end
    count += 1    # 5. very important: change the counter
# 6. AFTER: runs once, when the loop is finished
print("Loop finished")

i = 1
while i <= 5:
    print(i)       # plaseholder numbers
    i = i + 1
    
# Infinite Loop
count = 1
while count <= 5:
    print(count)
    count += 1     # count += 1 is missing, so it never stop

# use of break
count = 1
while count <= 10:
    if count == 4:
        break       # exit the loop immediately
    print(count)
    count += 1
# Output: 1 2 3

# use of continue
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue     # skip printing 3
    print(count)
# Output: 1 2 4 5

count = 1
while count <= 3:
    print(count)
    count += 1
else:
    print("Loop ended normally")

# Keep asking until the user types "exit"
command = ""
while command != "exit":
    command = input("Type something (exit to stop): ")
    print("You typed:", command)

total = 0
number = 1
while number <= 10:
    total += number
    number += 1
print("Sum =", total)

# Countdown
n = 5
while n > 0:
    print(n)
    n -= 1
print("Go!")

# Nested while loop
row = 1
while row <= 3:
    col = 1
    while col <= row:
        print("*", end=" ")
        col += 1
    print()         # new line
    row += 1

# Print numbers from 1 to 10
count = 1
while count <= 10:
    print(count)
    count += 1

print("Loop finished")

# countdown numbers 10 to 1
n = 10
while n > 0:
    print(n)
    n -= 1
print("Go count!")

# Print for even numbers 1 to 20
count = 1
while count <= 20:
    if count % 2 == 0:
        print(count)
    count += 1


# Print of 5 table (multiply)
table = 5
i = 1
while i <= 10:
    print(f"{table} × {i} = {table * i}")
    i += 1

num = int(input("Enter number: "))
total = 0

# Handle negative numbers by converting to absolute value
temp = abs(num)

while temp > 0:
    digits = temp % 10    # Extract the last digit
    total += digits        # Add the digit to the total sum
    temp = temp // 10

print("Sum of digits:", total)
# Not abs() use

num = int(input("Enter an integer: "))
total = 0

# If the number is negative, make it positive without using abs()
if num < 0:
    num = -num

while num > 0:
    digit = num % 10     # Extract the last digit
    total += digit       # Add the digit to the total sum
    num = num // 10      # Remove the last digit from the number

print("Sum of digits:", total)

# using of break
count = 1
while count <= 10:
    if count == 7:
        break         # exit the loop immediately
    print(f"Number of count:", count)
    count += 1

# Using of continue
count = 0
while count < 10:
    count += 1
    if count == 5:
        continue      # skip printing 5
    print(count)

x = 10
while x > 0:
    print(x)
    x -= 3
    
x = 10
while x > 0:
    x -= 3
    print(x)
n = 20
while n > 5:
    n -= 6
    print(n)
n = 20
while n > 5:
    print(n)
    n -= 6
# While loop example
count = 3

while count > 0:
    print("Countdown:", count)
    count = count - 1

print("Blast off!")

# Print only even number from 1 to 10
n = 1
while n <= 10:
    if n % 2 == 0:   # decision inside the loop
        print(n)
    n += 1          # update is OUTSIDE hte if, so it always runs

# Count how many numbers from 1 to 20 are divisible by 3, and add them up
n = 1
count = 0
total = 0
while n <= 20:
    if n % 3 == 0:
        count += 1
        total += n
    n += 1
print("Count:", count)
print("Total:", total)

# Label each number from 1 to 6
n = 1
while n <= 6:
    if n % 6 == 0:
        print(n, "multiple of 6")
    elif n % 2 == 0:
        print(n, "even")
    else:
        print(n, "odd")
    n += 1

# Find the first number above 100 that is divisible by 7
n = 101
while True:           # runs until break
    if n % 7 == 0:
        print("Found:", n)
        break
    n += 1

# Print 1 to 10 but skip multiples of 3
n = 0
while n < 10:
    n += 1            # update BEFORE countinue, otherwise infinite loop
    if n % 3 == 0:
        continue      # jump back to the condition check
    print(n)  

# Give the user 3 attempts to enter the correct password
attempts = 0
while attempts < 3:
    password = input("Enter password: ")
    if password == "1234":
        print("Login successful")
        break
    attempts += 1
    print("Wrong password. Attempts used:", attempts)
else:
    print("Account locked")   # runs only if the loop ended WITHOUT break

# While Loop under Nested if
# Read numbers until the user enters 0, count positives and negatives
positive = 0
negative = 0
num = int(input("Enter a number (0 to stop): "))
while num != 0:
    if num > 0:
        positive += 1
    else:
        negative += 1
    num = int(input("Enter a number (0 to stop): "))   # update = ask again
print("Positive:", positive, "Negative:", negative)

# Find the sum of odd numbers from 1 to 30
num = 1
total = 0

while num <= 30:
    if num % 2 != 0:
        total += num
    num += 1

print("Sum of odd numbers:", total)

# Q 1... Print multiples of 5  from 1 to 30
num = 1

while num <= 30:
    if num % 5 == 0:
        print(num)
    num += 1

# Q 2... Find the sum of even numbers from 1 to 50
num = 1
total = 0

while num <= 50:
    if num % 2 == 0:
        total += num
    num += 1

print("Sum of even numbers:", total)

# Q 3... Print Fizz, Buzz, or FizzBuzz from 1 to 15
num = 1

while num <= 15:
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)

    num += 1

# Q 4... Print first number after 200 divisible by 13
num = 201

while True:
    if num % 13 == 0:
        print("Found:", num)
        break
    num += 1

# Q 5... Print 1 to 20 but skip multiple of 5
num = 0

while num < 20:
    num += 1            # update BEFORE continue, otherwise infinite loop
    if num % 5 == 0:
        continue        # jump back to the condition check
    print(num)

# Q 6... Give the user 3 attempts to enter the correct password
attempts = 0

while attempts < 3:
    password = input("Enter password: ")
    if password == "4321":
        print("Login successful")
        break
    attempts += 1
    print("Wrong password. Attempts used:", attempts)
else:
    print("Card blocked")
    
# 7... Take numbers until the user enters -1
# Find the sum of even numbers only
total = 0

while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    if num % 2 == 0:
        total += num

print("Sum of even numbers:", total)

# Q1... Check even or odd using remainder
num = 14
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q2... (Factorial 5! = 120) Multiple number from n down to 1
n = 5
result = 1
while n > 0:
    result *= n
    n -= 1
print("Factorial:", result)

# Q3... Pick the last digit and build the reversed number
num = 1230
reverse = 0
while num > 0:
    digit = num % 10       # last digit
    reverse = reverse * 10 + digit
    num = num // 10        # remove last digit
print("Reverse:", reverse) #321

# Q4... A prime number has no divisor between 2 and n-1
n = 15
is_prime = n > 1
i = 2
while i < n:
    if n % i == 0:
        is_prime = False
        break
    i += 1
print(is_prime)  # False

# Basic While Loop Example
count = 3

# Loop runs as long as count is greater than 0
while count > 0:
    print("Countdown:", count)
    count = count - 1   # VERY IMPORTANT: Decrease count by 1

print("Blast off!")

# While Loop with User Input
# Keep asking until the correct password is entered
password = ""

while password != "python123":
    password = input("Enter the password: ")

print("Access Granted. Welcome!")

# Q1.. Basic While Loop Example
number = 5

# Loop runs as long as number is greater than 0
while number > 0:
    print("Countdown:", number)
    number -= 1

print("Loop finished") 
 
