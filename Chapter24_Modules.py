# Topic 1: Import the whole built-in math module
import math

# Access function using module_name.function_name
print("Square root of 16:", math.sqrt(16))
print("Value of Pi is:", math.pi)

# Import only specific items from the module
from math import sqrt, pi

# Topic 2: Directly use without 'math.' prefix
print("Square root of 25 is:", sqrt(25))
print("Pi:", pi)

# Topic 3: Import module with a short alias name
import math as m

print("Power:", m.pow(2, 3))    # 2^3 = 8.0

# Topic 4: Main file: Importing our custom module
import my_calculator

# Use function from my_calculator
print("Products:", my_calculator.multiply(10, 5))

# Topic 5: Using the math module
import math

print(math.sqrt(16))
print(math.pi)
print(math.floor(4.7))
print(math.ceil(4.2))
print(math.factorial(5))

# Topic 6: Different ways to import
import math                     # use as math.sqrt()
print(math.sqrt(25))

from math import sqrt, pi       # take only what you need, no "math." needed
print(sqrt(36))
print(pi)

import math as m                # short nickname
print(m.sqrt(9))

# Topic 7: Using the random module
import random

print(random.randint(1, 10))                    # random whole number from 1 to 10
print(random.choice(["Apple", "Banana", "Kiwi"]))   # pick one item

cards = [1, 2, 3, 4, 5]
random.shuffle(cards)                            # shuffles the list in place
print(cards)

# Topic 8: Working with date and time
from datetime import datetime, date, timedelta

now = datetime.now()
print(now.strftime("%d-%m-%Y"))
print(now.strftime("%H:%M:%S"))

today = date.today()
print(today + timedelta(days=10))

# Topic 9: Import the datetome class from the datetime module
from datetime import datetime

# Get the current date and time
now = datetime.now()

# Format time in 12-hour format with AM/PM
time_12hr = now.strftime("%I:%M %p")

# Get the full day and month names
day_name = now.strftime("%A")
month_name = now.strftime("%B")

# Combine then into a readable date string
full_date = now.strftime("%A, %d %B %Y")

# Print the results
print("Time (12-hour):", time_12hr)
print("Day:", day_name)
print("Month:", month_name)
print("Full date:", full_date)

# Create your own custom format by mixing text and codes
format_1 = now.strftime("%d/%m/%Y")
format_2 = now.strftime("Today is %A, %d %b %Y")
format_3 = now.strftime("Time: %I:%M:%S %p")

# Print all custom formats
print(format_1)
print(format_2)
print(format_3)

# Topic 11: time and os modules
import time
import os

print("Wait for 2 second...")
time.sleep(2)                       # program pauses for 2 seconds
print("Done waiting")

print(os.getcwd())                  # show the current working folder
print(os.path.exists("notes.txt"))  # True if the file exists (we used this earlier)

# Topic 12: Importing our own module
import my_tools

print(my_tools.add(5, 3))
print(my_tools.square(4))

# Topic 13: Exploring a module with dir() and help()
import math

print(dir(math))                        # list of everything inside math
help(math.sqrt)                         # show how sqrt works

# Topic 14: Handling a missing module safely
try:
    import requests
except ModuleNotFoundError:
    print("requests is not installed. Run: pip install requests")

# Topic 14: Saving and loading a dictionary with json
import json

student = {"name": "Rahul", "age": 23, "marks": [85, 90]}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)      # dictionary -> file

with open("student.json", "r") as file:
    data = json.load(file)                  # file -> dictionary

print(data["name"])
print(data)

# Topic 15: Counting with Counter
from collections import Counter

count = Counter("mississippi")
print(count)
print(count.most_common(2))

# Topic 16: Same "random" numbers every run
import random
random.seed(7)                  # fixes the random sequence
print(random.randint(1, 20))    # same number on every run

# Q1:... Import the whole built-in math module
import math

print(math.sqrt(144))
print(math.floor(7.5))
print(math.ceil(7.5))

# Q2:... Import pi from the built-in math module
from math import pi

# Set the radius of the circle
r = 5

# Calculate the area of the circle
area = pi * r * r

# Print the area rounded to 2 decimal places using an f-string
print(f"{area:.2f}")

# Q3:... Using the random module
import random

print(random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango", "Kiwi"]
print(random.choice(fruits))

# Q4:... Import the datetime class from the datetime module
from datetime import datetime

# Get the current date and time
now = datetime.now()

# Format date as dd-mm-yyyy and time
current_date = now.strftime("%d-%m-%Y")
current_time = now.strftime("%H:%M")

# Print the formatted date and time
print("Date:", current_date)
print("Time:", current_time)

# Q5:... Working with dice game (Import the random module)
import random

# Roll two dice (random number from 1 to 6 for each)
dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

# Calculate the total of both dice
total = dice1 + dice2

# Print both dice values and their total
print("Dice 1:", dice1)
print("Dice 2:", dice2)
print("Total:", total)

# Print "Lucky!" if the total is 7
if total == 7:
    print("Lucky!")

# Q6:... Import the date class from the datetime module
from datetime import date

# Get today's date and set the target date (1 January 2027)
today = date.today()
new_year = date(2027, 1, 1)

# Subtract today from new_year
difference = new_year - today

# Extract only the number of days
days_left = difference.days

# Print the remaining days
print("Days left for New Year 2027:", days_left)

# Q7:... Import the custom module my_tools
import my_tools

# Call each function once and print the output
print("Add:", my_tools.add(5, 3))
print("Square:", my_tools.square(4))
print("Is 10 even?:", my_tools.is_even(10))

# Q8:... Import the random module

# Pick a secret number between 1 and 20
# Tip: For testing first, change this line to: secret = 7
secret = random.randint(1, 20)
attempts = 0

# Keep asking until the user guesses the right number
while True:
    try:
        guess = int(input("Guess a number (1 to 20): "))
    except ValueError:
        print("Enter a number")
        continue

# Increase attempt count only for valid number inputs
    attempts += 1

    # Compare the guess with the secret number
    if guess == secret:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")

# Q9:... Importing module for json file handling
import json

# Create a list of 2 students, each student is a dictionary
students = [{"name": "Rahul", "marks": 85}, {"name": "Priya", "marks": 92}]

# Save the list into student.json file
with open("student.json", "w") as file:
    json.dump(students, file, indent=4)     # indent=4 makes the file readable
    
# Load the list back from student.json file
with open("student.json", "r") as file:
    loaded_students = json.load(file)        # converts JSON text into Python list

# Print the name of every student
for student in loaded_students:
    print(student["name"])

# Q10: importing Counter class for counting
from collections import Counter

# Step 1: The word to analyze
word = "banana"

# Count how many times each letter appears
letter_counts = Counter(list(word))

# Get the most common letter (first element of first tuple)
most_common_letter = letter_counts.most_common(1)[0][0]

# Print the result
print(most_common_letter)

# Step 2: Counting with counter
count = Counter("banana")
print(count.most_common(1))
