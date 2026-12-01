# If-elif-else
marks = 75

if marks >= 90:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

marks = 72
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")
    
# Example 3. If-Elif-Else (Multiple conditions)
marks = 40

if marks >= 90:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

# Store a number in the variable 'num'
num = -5

# Check if the number is greater than 0
if num > 0:
    print("The number is positive.")
# Check this only if the first condition is False
elif num < 0:
    print("The number is negative.")
# Runs only if all condotion above all False
else:
    print("The number is zero.")

# This line always runs
print("Check completed.")

# Take integer from the user and store it in "marks"
marks = int(input(("Enter your marks: ")))

# Check if the marks are greater than or equal to 90
if marks >= 90:
    print("Grade A.")
# Check this only if the first condition is False
elif marks >= 75:
    print("Grade B.")
# Check this only if the above conditions are False
elif marks >= 45:
    print("Grade C.")
# Runs only if all conditions above are False
else:
    print("Fail.")

age = int(input("Enter your age: "))

if age <= 12:
    print("Child")
elif age <= 19:
    print("Teenagar")
elif age <= 59:
    print("Adult")
else:
    print("Senior Cityzen")

# This line always runs
print("Check completed.")
