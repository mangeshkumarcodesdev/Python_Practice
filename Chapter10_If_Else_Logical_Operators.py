 # Simple If
marks = 85
if marks > 80:
    print("You got an A grade!")

print("Program finished.")
age = 21
if age >= 18:
    print("You can vote")
print("Done!")

# If-Ilse
age = 15
if age >= 18:
    print("You can vote.")
else:
    print("You cnnot vote.")

correct_password = "1234"

user_password = input("Enter Password: ")

if user_password == correct_password:
    print("Login Succssful")
else:
    print("Wrong Password")
    
age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("A is greater")
else:
    print("B is greater")

# Store the user's email address
email = "user@mail.com"

# Check if '@' exists inside the email string
if "@" in email:
    print("Valid email address.")
else:
    print("Invalid email address.")

# store a username
username =  "Rahul1234"

# Check if there is NO space in the username
if " " not in username:
    print("Valid username.")
else:
    print("Username cannot contain spaces.")
    
# Store the value 1 inside the variable 'count'
count = 1
# Check if 'count' is equal to 1
if count == 1:
    # The block runs only when the condition is True
    print("Process started!")
else:
    # this block runs only when the condition is False
    print("count is not 1.")

# This line is outside the if-else block, so it always runs
print("Program finished.")

# Set the initial score
score = 10

# Add 5 to the current score
score = score + 10

# Check if the score is greater than 15
if score > 15:
    # Runs if the condition is True
    print("You passed!")
else:
    # Runs if the codition is False
    print("Try again.")

# Print the final score outside the if-else block
print("Final score:", score)

# Set the initial score
marks = 85

# Check if 'marks' greater than 45
if marks > 45:
    # Runs if the codition is True
    print("You passed!")
else:
    # Runs if the codition is False
    print("You failed!")

# Print the final marks ouside the if-else block
print("Final marks:", marks)

age = 20

if age >= 18:
    print("You are an adult.")
    print("You can vote!")
else:
    print("You are a minor.")
    print("You cannot vote yet.")

print("\n----------------------\n")

# Example . Chacking password
password = "python123"

if password == "python123":
    print("Login successful! Welcome.")
else:
    print("Error: Incorrect password!")

print("\n-----------------------\n")


# 1. and Operator Example
# Store student's marks and attendence percentage
marks = 60
attendance = 80

# Both conditions must be True to pass
if marks >= 45 and attendance >= 75:
    print("you passed the exam.")
else:
    print("You failed the exam.")

age = 20
has_passed_test = True

if age >= 18 and has_passed_test == True:
    print("You can get a Driving License.")
else:
    print("You cannot get a license.")

# Take username and password as input from the user
username = input("Enter username: ")
password = input("Enter password: ")

# Both conditions must be True for successfully login
if username == "admin" and password == "1234":
    print("Login successful!")
else:
    print("Invalid username or password.")
    print("Access denied")

# 2. or Operator Example
# Store the current day
day = "Sunday"

# At least one condition must be True
if day == "Saturday" or day == "Sunday":
    print("It is a Holiday!")
else:
    print("It is a working day.")

has_ticket = False
is_senior_cityzen = True

if has_ticket == True or is_senior_cityzen == True:
    print("You can enter the park.")
else:
    print("You need to buy a ticket.")

# 3. not Operator Example
# Store whenther it is raining
is_raining = False

# 'not' reverses False into Frue
if not is_raining:
    print("You can go outside.")
    print("Let's go outside to play!")
else:
    print("Stay inside.")

# If-Else with Logical Operators
attendance = 80
marks = 45

print("Checking Result...")

if attendance >= 75 and marks >= 40:
    print("Result: Pass!")
else:
    print("Result: Fail. Please work harder.")

print("--------------------------")
day = "Suday"

if day == "Sunday" or day == "Saturday":
    print("It's a weekend! No school today.")
else:
    print("It's a working day.")

# If-Else with Operators
num = int(input("Enter a number. "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# With Truthy and Falsy
name = ""
if name:
    print("Name Entered")
else:
    print("name is empty")

# One-line If
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)

# Practice
# Example 1: If-Else
age = 16
if age >= 18:
    print("Adult")
else:
    print("Minor")
# Example 2: If-Elif-Else
# Take the number as input from the user convert in to a float
num = float(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# Example 3: If-Else
# Take the number as input from the user status
num = int(input("Enter a number: "))
# Check if the number is even (remainder 0 when diveded by 2)
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
    
# Example 4: If-Elif-else
marks = 85
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Fail")

# Example 5: If-Elif-Else with and Logical Operator
# Take 3 numbers as input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

# Compare the numbers using 'and' to find the Largest
if num1 >= num2 and num1 >= num3:
    print("The largest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("The largest number is:", num2)
else:
    print("The largest number is:", num3)

# Example 6: If-Else with Username and password
username = "admin"
password = "1234"
if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Wrong details")

# Example 7: If-Elif-Else
x = 15
if x > 10:
    print("A")
elif x > 5:
    print("B")
else:
    print("C")

# Example 8: Nested If
x = 15
if x > 10:
    print("A")

    if x > 5:
        print("B")

else:
    print("C")

# Example 1: If-Else with or and in
day = "Sat"
# Check if the day is Sat or Sun using the 'or' operator
if day == "Sat" or day == "Sun":
    print("It is a weekend.")
else:
    print("It is a weekday.")

# Check if the day is Sat or Sun using the 'in' operator
if day in ["Sat", "Sun"]:
    print("It is a weekend.")
else:
    print("It is a weekday.")

# Example 2: Check the not and True and False Logical Operators
print(not True and False)
print(not(True and False))

# Example 3: If with not and check even and odd
x = 7
if not x % 2 == 0:
    print("Odd:", x)
else:
    print("Even:", x)

# Example 4: If-Else
# Ask the user if they have a ticket
answer = input("Do you have a ticket? (yes/no): ")

# Check if the answer is not "yes"
if answer != "yes":
    print("Entry denied")
else:
    print("Welcome")
