# Topic 1: Step 1: Write to a file using "w" mode
file = open("notes.txt", "w")         # open (or create) the file for writing
file.write("Hello Python\n")          # \n means go to the next line
file.write("File Handling is easy\n")
file.close()                          # always close the file after work
# Step 2: Open file in write mode ('w'). Creates file if it does't exist.
with open("my_notes.txt", "w") as file:
    file.write("Hello, this is my first file.\n")
    file.write("Python File Handling is easy.\n")

print("Data written successfully!")

# Q1:.. Step 1: Writing to a file ('w' mode)
with open("student.txt", "w") as file:
    file.write("Mangesh.\n")
    file.write("Azamgarh.\n")

print("All data written successfully!")

# Step 2: Reading from a file ('r' mode)
with open("student.txt", "r") as file:
    content = file.read()
    print(content)
    
# Step 3: Appending new data to existing file ('a' mode)
with open("student.txt", "a") as file:
    file.write("Course: Python\n")

print("New line appended!")

# Topic 2: Step 1: Reading the whole file using "r" mode
file = open("Notes.txt", "r")
content = file.read()               # read everithing as one string
print(content)
file.close()

# Step 2: Open file in read mode ('r') used with
with open("my_notes.txt", "r") as file:
    content = file.read()
    print("--- File Content ---")
    print(content)

# Topic 3: Defferent ways to read a file
file = open("notes.txt", "r")
print(file.readline().strip())        # read only the first line
print(file.readline().strip())        # reads the text line
file.close()

file = open("notes.txt", "r")
lines = file.readlines()              # reads all lines into a list
print(lines)                          # ['Hello Python\n', 'File handling is easy\n']
file.close()

file = open("notes.txt", "r")
for line in file:                     # loop reads one line at a time
    print(line.strip())               # strip() remove the extra \n
file.close()

# Topic 4: Step 1: Adding new data at the end using "a" mode
file = open("notes.txt", "a")                 # append: keeps old data, adds at the end
file.write("Learning ADCA\n")
file.close()
file = open("notes.txt", "r")
print(file.read())
file.close()

# Step 2: Appending new data to exiting file
with open("my_notes.txt", "a") as file:
    file.write("This line was added later using later using append mode.\n")

print("New line appended!")
# Topic 5: "w" mode deletes old content
file = open("notes.txt", "w")         # old content is erased here!
file.write("Only this line is left\n")
file.close()

file = open("notes.txt", "r")
print(file.read())                    # only this line is left
file.close()

# Topic 6: Using the with statement (auto close)
with open("notes.txt", "w") as file:
    file.write("Line 1\n")
    file.write("Line 2\n")
    file.write("Line 3\n")

with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())

# Topic 8: Checking if a life exists
import os

if os.path.exists("notes.txt"):
    print("File found")
else:
    print("file not found")

# Topic 9: Writing multiple lines using a loop and f-string
students = {"Amit": 85, "Rahul": 72, "Zoya": 90}

with open("marks.txt", "w") as file:
    for name, marks in students.items():
        file.write(f"{name},{marks}\n")

with open ("marks.txt", "r") as file:
    print(file.read())

# Topic 10: Syntax of open()
# open(file, mode, encoding)
#   file        -> parameter: name (or path) of the file
#   mode        -> parameter: "r", "w", "a" etc. (default value is "r")
#   encoding    -> parameter: how text is stored (use "utf-8")

file = open("notes.txt", "w", encoding="utf-8")    # these three values are arguments
file.close()

file = open("notes.txt")           # mode not given, so defult "r" is used
file.close()

# Topic 11: Parameter vs Argument
def greet(name, city):               # name and city are PARAMETERS
    print(f"Hello {name} from {city}")

greet("Mangesh", "Azamgarh")         # "Mangesh" and "Azamgarh" are ARGUMENTS
greet(city="Delhi", name="Amit")     # keyword arguments: order does not matter

# Topic 11 (continued): Parameters and arguments in open() and write()
file = open("notes.txt", "w")              # "notes.txt"    -> argument for parameter file
                                           # "w"            -> argument for parameter mode
file.write("Hello\n")                      # "Hello\n"      -> argument for write()
file.close()

file = open(file="notes.txt", mode="r")      # same call, using keyword arguments
file.close()

# Q1:... Write to a file using "w" mode
with open("student.txt", "w") as file:
    file.write("Mangesh\n")
    file.write("Azamgarh\n")

# Q2:... Read to a file using "r" mode
with open("student.txt", "r") as file:
    print(file.read())

# Q3:... Adding new data at the end using "a" mode
with open("student.txt", "a") as file:
    file.write("Course: ADCA\n")

with open("student.txt", "r") as file:
    print(file.read())
# Q4:... Initialize a counter variable starting from 1
counter = 1

# open the file read mode ('r') using 'with' statement
with open("student.txt", "r") as file:
    # Read the file line by line using a for loop
    for line in file:
        # Remove extra newline character from the end and print with line number
        print(f"{counter}: {line.strip()}")

        # Increment the counter by 1 for the next line
        counter += 1

# Q5:... Step 1: Write numbers 1 to 10 into 'numbers.txt', each on a new line
with open("numbers.txt", "w") as file:
    for num in range(1, 11):
        # Write each number as a string followed by a newline character '\n'
        file.write(f"{num}\n")

# Step 2: Read the file and calculate the sum of all numbers
total = 0
with open("numbers.txt", "r") as file:
    for line in file:
        # Remove extra spaces/newline, convert string to integer, and add to total
        total += int(line.strip())

# Print the final sum
print(f"Total sum: {total}")

# Q6:... List of fruits
fruits = ["Apple", "Banana", "Mango", "Kiwi"]

# Step 1: Write each fruit to 'fruits.txt' on a new line
with open("fruits.txt", "w") as file:
    for fruit in fruits:
        # Write the fruit name followed by a newline character '\n'
        file.write(f"{fruit}\n")

    # Step 2: Read the file and count the total number of lines
with open("fruits.txt", "r") as file:
    # Read all lines into a list
    lines = file.readlines()
    # Count how many items (lines) are in the list
    line_count = len(lines)

# Print the total number of lines
print(f"Total lines: {line_count}")

# Q7:... Open the file in read mode
with open("student.txt", "r") as file:
    lines = file.readlines()

# Count the total number of lines
line_count = len(lines)

# Inititialize word counter
word_count = 0

# Loop through each line to count words
for line in lines:
    words = line.split()   # Split the line into a list of words
    word_count += len(words)

# Print both count
print(f"Total lines: {line_count}")
print(f"Total words: {word_count}")

# Q8:... Original dictionary of students and their marks
students = {"Amit": 85, "Rahul": 72, "Zoya": 90}

# Step 1: Write student data to 'marks.txt' in 'Name, Marks' format
with open("marks.txt", "w") as file:
    for name, marks in students.items():
        # Write each student's name and marks separated by a comma
        file.write(f"{name},{marks}\n")

# Step 2: Write 'marks.txt' and store the data in a new dictionary
new_students = {}
with open("marks.txt", "r") as file:
    for line in file:
        # Remove '\n' from the end and split the text at the comma ','
        name, marks = line.strip().split(",")
        # Convert marks from string to integer and add to the new dictionary
        new_students[name] = int(marks)

# Step 3: Find the student with the highest marks
topper_name = ""
highest_marks = -1

for name, marks in new_students.items():
    if marks > highest_marks:
        highest_marks = marks
        topper_name = name

# Step 4: Print the topper using an f-string
print(f"Topper: {topper_name} with {highest_marks} marks")
