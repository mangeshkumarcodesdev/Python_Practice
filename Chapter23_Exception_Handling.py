# Topic 1: Basic try-except example
try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)
except ZeroDivisionError:
    print("Error: You cannot divide a number by zero.")
    
print("Program continues safely.")

# Topic 2: Handling specific error (valueError)
try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)
except ValueError:
    print("Invalid input! Please enter nombers only.")

# Topic 3: Safe file opening with try-except
try:
    with open("unknown.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: The file does not exist.")

# Task 1: Handle invalid number conversion
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("That is not a valid number!")

# Task 2: Handle division by zero
try:
    num1 = 20
    num2 = 0
    print(num1 / num2)
except ZeroDivisionError:
    print("Cannot divide by zero!")
# Topic 4: basic try and except
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")

print("Program continues")

# Topic 5: try-except-else example
try:
    number = int(input("Enter a valid number: "))
except ValueError:
    print("Enter: That was not a number.")
else:
    print("Great! Number accepted:", number)

# Topic 6: finally block example
try:
    print("Opening resources...")
    result = 10 / 0
except ZeroDivisionError:
    print("Math Error: Cannot divide by zero.")
finally:
    print("Cleanup done. Closing resources.")

# topic 7: Multiple exceptions and capturing error message
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Division:", a / b)
except (ValueError, ZeroDivisionError) as e:
    print("Error occurred ->", e)

# Topic 8: Raising custom error manually
def check_age(age):
    if age < 18:
        # Manually throw a ValueError
        raise ValueError("Age must be 18 or above.")
    return "You are eligible."

try:
    print(check_age(15))
except ValueError as e:
    print("caught an error:", e)

# Topic 9: Handling wrong input from the user
try:
    age = int(input("Enter your age: "))
    print(f"Next year you will be {age + 1}")
except ValueError:
    print("Please enter a valid number")

# Topic 10: Multiple except blocks and the error massage
numbers = [1, 2, 3]
student = {"name": "Rahul"}

try:
    print(numbers[5])
except IndexError:
    print("Index is out of range")
try:
    print(student["age"])
except KeyError:
    print("Key not found")

try:
    print(10 / 0)
except Exception as e:
    print("Error:", e)

# Topic 11: else and finally
try:
    number = int("25")
except ValueError:
    print("Invalid number")
else:
    print("No error, number is", number)
finally:
    print("This always runs")

# Topic 12: Safe file reading
try:
    with open("missing.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")

# Topic 13: Raising our own error
age = -5

try:
    if age < 0:
        raise ValueError("Age cannot be negative")
    print("Age is valid")
except ValueError as e:
    print(e)

# Topic 14: Keep asking until the input is valid
while True:
    try:
        number = int(input("Enter a number: "))
        break                         # valid input, so leav the loop
    except ValueError:
        print("Invalid input, try again")

print(f"You entered {number}")

# Q1:... Basic try-except example
try:
    num1 = 10
    num2 = 0
    print("Division:", num1 / num2)
except ZeroDivisionError:
    print("Cannot divide by zero")

print("Program continues")

# Q2:...  ValueError
try:
    number = int("abc")
except ValueError:
    print("Invalid number")

# Q3:... IndexError
fruits = ["Apple", "Banana"]
try:
    print(fruits[5])
except IndexError:
    print("Index is out of range")
    
# Q4:... Create a dictionary with only the "name" key
student = {"name": "Rahul"}
try:
    # try to access and print a key that does not exist
    print(student["age"])
except KeyError as e:
    print("Missing key:", e)

# Q5:... Step 1: Multiple exceptions and capturing error message
try:
    # take two numbers from the user convert them to float
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Divide the first number by the second
    result = num1 / num2
    print("Result:", result)

except ValueError:
    # Run if the user enters text instead of a valid number
    print("Invalid input! Please enter valid numbers only.")

except ZeroDivisionError:
    # Runs if the second number is zero
    print("Cannot divide by zero! Please enter a non-zero second number.")

# Step 2:  Multiple exceptions and capturing error message
try:
    # Take two integer numbers from the user
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Use // (floor division) to get the result without a decimal
    result = num1 // num2
    print("Result:", result)

except ValueError:
    # Run if the user enters text or a decimal number like 10.5
    print("Invalid input! Please enter whole numbers only.")

except ZeroDivisionError:
    # Runs if the second number is zero
    print("Cannot divide by zero! Please enter a non-zero second number.")

# Q6:...  Ask the user to enter the file name
filename = input("Enter the filename: ")

try:
    # Open the file in read 'r' mode and print each line
    with open(filename, "r") as file:
        for line in file:
            print(line.strip())

except FileNotFoundError:
    # Runs if the given file does not exist
    print("file not found")

finally:
    # Always runs, whether an error or not
    print("Done")

# Q7:...  Keep asking until the user enters a positive integer
while True:
    try:
        number = int(input("Enter a positive number: "))

        # Check our condition and manually raise ValueError if invalid
        if number <= 0:
            raise ValueError("Number must be greater than 0.")

        break      # valid input, so leave the loop

    except ValueError as e:
        print("Invalid input:", e)

print(f"You entered {number}")

# Q8:... Step 1: Create marks.txt with student data
with open("marks.txt", "w") as file:
    file.write("Amit,85\n")
    file.write("Rahul,abc\n")
    file.write("Zoya,90\n")

# Step 2: Set up counters for total marks, valid entries, and invalid lines
total_marks = 0
valid_count = 0
invalid_lines = 0

# Step 3: Read the file and safely convert each student's marks
try:
    with open("marks.txt", "r") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue    # Skip blank lines if any
            try:
                # Split by comma and convert marks to an integer
                name, marks_str = clean_line.split(",")
                marks = int(marks_str)

                total_marks += marks
                valid_count += 1
            except ValueError:
                # Skip the invalid line and increase the invalid counter
                invalid_lines += 1

    # Step 4: Calculate average only if at least one valid mark exists
    if valid_count > 0:
        average = total_marks / valid_count
        print(f"Average: {average}")
    else:
        print("Average: 0 (No valid marks found)")

    print(f"Invalid lines: {invalid_lines}")

except FileNotFoundError:
    print("Error: marks.txt file not found.")
                
