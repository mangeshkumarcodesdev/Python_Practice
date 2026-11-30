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
