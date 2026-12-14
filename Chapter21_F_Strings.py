# Topic 1: Normal print vs f-string
# Three ways to print a sentence with variables
name = "Rahul"
age = 23

print("My name is " + name + " and age is " + str(age))  # needs str() for the number
print("My name is", name, "and age is", age)             # commas add spaces automatically
print(f"My name is {name} and age is {age}")             # f-strings: clean and easy

# Topic 2: Using expressions inside curly braces
a = 10
b = 5
name = "Rahul"
age = 23

print(f"Sum of {a} and {b} is {a + b}")             # calculation inside braces
print(f"Name in capital: {name.upper()}")           # calling a string method
print(f"Is adult: {age >= 18}")                     # comparison gives true or False

# Topic 3: Controlling decimal places with :.2f
price = 99.5678

print(f"{price:.2f}")       # 2 digits after decimal -> 99.57
print(f"{price:.1f}")       # 1 digit after decimal -> 99.6
print(f"{price:.0f}")       # no decimal            -> 100

marks = 450
total = 500
percent = marks / total * 100
print(f"Percentage: {percent: .1f}%")    # 90.0%
ratio = 0.9
print(f"{ratio:.0%}")        # :% multiplies by 100 and adds % sign -> 90%

# Topic 4: Width and alignment
print(f"{'Name':<10}{'Marks':>5}")     # Name left in 10 spaces, Marks right in 5
print(f"{'Amit':<10}{85:>5}")
print(f"{'Rahul':<10}{72:>5}")

print(f"{'Python':^20}")               # center in 20 spaces
print(f"{'Python':*^20}")              # fill empty space with * instead of spaces

print(f"{7:02d}")                      # pad with zero to 2 digits -> 07

# Topic 5: Thousands separator
salary = 1234567
print(f"Salary: {salary:,}")

amount = 1234567.891
print(f"Amount: {amount:,.2f}")

# Topic 6: Dictionary value, literal braces and debug mode
student = {"name": "Rahul", "city": "Lucknow"}

print(f"{student['name']} lives in {student['city']}")  # use single quotes inside double quotes

name = "Rahul"
print(f"{{name}} = {name}")       # {{ }} prints real curly braces -> {name} = Rahul
print(f"{name=}")                 # debug mode shows variable name and value -> name='Rahul'

# Topic 7: old formatting methods
name = "Rahul"
age = 23
price = 99.5678

# Method 1: str.format()
print("Name: {} Age: {}".format(name, age))
print("Price: {:.2f}".format(price))

# Method 2: % operator (pldest style)
print("Name: %s Age: %d" % (name, age))
print("Price:%.2f" % price)

# Q1:... Print name and city using f-string
name = "Amit"
city = "Delhi"

print(f"I'm {name} from {city}")

# Q2:... Using expressions inside curly braces
a = 15
b = 4

print(f"Sum of {a} and {b} is {a + b}")
print(f"Subtraction of {a} and {b} is {a - b}")
print(f"Product of {a} and {b} is {a * b}")

# Q3:... Print the total bill with 2 decimal places
price = 249.5
qty = 3

print(f"Total bill: Rs. {price * qty:.2f}")

# Q4:... Percentage with 2 decimal places
# Store obtained marks and total marks
marks = 432
total = 500

# Calculate percentage
percentage = (marks / total) * 100

# Print percentage with 2 decimal places
print(f"Percentage: {percentage:.2f}%")

# Q5:... Print the table of 5 using a for loop
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# Q6:... Thousands separator
salary = 98765432
print(f"Salary: {salary:,}")

hour = 7
minute = 5
print(f"Time: {hour:02d}:{minute:02d}")

# Q7:... Create a dictionary of students and their marks with f-string
students = {"Amit": 85, "Rahul": 72, "Zoya": 90}

# print the table heading
print(f"{'Name':<10}{'Marks':>5}")

# Print the line of 15 dashes
print("-" * 15)

# Print student names and marks
for name, marks in students.items():
    print(f"{name:<10}{marks:>5}")

# Q8:... Mini bill:
# Create a list of items with price and quantity
items = [("Pen", 10, 5), ("Notebook", 50, 3), ("Eraser", 5, 2)]

# Initialize the grand total
grand_total = 0

# Print the table heading
print(f"{'Item':<12}{'Price':>8}{'Qty':>6}{'Amount':>10}")

# Print a line of 36 dashes
print("-" * 36)

# Calculate and print each item's amount
for item, price, qty in items:
    amount = price * qty
    grand_total += amount

    print(f"{item:<12}{price:>8.2f}{qty:>6}{amount:>10.2f}")

# Print the bottom line
print("-" * 36)

# Print the grand total with 2 decimal places
print(f"{'Grand Total':<26}{grand_total:>10.2f}")
