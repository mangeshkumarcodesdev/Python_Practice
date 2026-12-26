# Topic 1: Create the Student class
class Student:
    pass

# Creat two objects
student1 = Student()
student2 = Student()

# Topic 2: The Simplest class and object
class Student:
    pass                        # empty class for now

s1 = Student()                  # creating an object
print(type(s1))                 # <clas '__.Student'>

# Topic 3: Basic class and Object
# Define a simple class (blueprint)
class Student:
    name = "Mangesh"
    city = "Azamgarh"

# Create an object (real instance) from the class
student1 = Student()

# Access data using object name
print(student1.name)
print(student1.city)

# Check whether both variables refer to the same object
print(student1 is student2)                         # False

# Topic 4: Create a Student class
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create objects
student1 = Student("Mangesh", 21)
student2 = Student("Rahul", 22)

# Print student information
print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)

# Topic 5: __init__ and self
class Student:
    def __init__(self, name, marks):
        self.name = name        # store name inside this object
        self.marks = marks      # store marks inside this object

s1 = Student("Rahul", 85)
s2 = Student("Zoya", 90)

print(s1.name, s1.marks)
print(s2.name, s2.marks)

# Topic 5: Class with __init__ and self
class car:
    # __init__ runs automatically when an object is created
    def __init__(self, brand, color):
        self.brand = brand      # Store data in this object
        self.color = color

# Create two different objects from the same class
car1 = car("Honda", "Red")
car2 = car("Toyota", "White")

print("Car 1:", car1.brand, car1.color)
print("Car 2:", car2.brand, car2.color)

# topic 6: Adding a method inside a class
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    # Method to display car details
    def show_details(self):
        print(f"{self.brand} is running at {self.speed} km/h")

# Create object and call its method
car1 = Car("Honda", 120)
car1.show_details()

# Topic 7: Methods inside a class
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

    def is_pass(self):
        return self.marks >= 33

s1 = Student("Rahul", 85)
s1.show()
print(s1.is_pass())

# Topic 8: Changing and adding attributes
s1 = Student("Rahul", 85)
s1.marks = 95                   # Change exiting value
s1.show()

s1.city = "Azamgarh"            # add a new attribute only to s1
print(s1.city)

# Topic 9: Create the Student class
class Student:
    # 'name' and 'age' here are PARAMETERS (temporary inputs)
    def __init__(self, name, age):
        # self.name and self.age are INSTANCE ATTRIBUTES (permanent data)
        # we are assinging the value of the parameter to the attribute
        # Attribute = parameter
        self.name = name
        self.age = age

    def show_details(self):
        # we use 'self' to access the attributes inside other methods
        print(f"Student Name: {self.name}, Age: {self.age}")

# Creating objects
# "Rahul" and 20 are passed as arguments to the parameters
s1 = Student("Rahul", 20)
s2 = Student("Priya", 22)

# Accessing attributes directly from the object
print(s1.name)      # Accessing instance attribute of s1
s2.show_details()   # Accessing attributes via a method
        
# Topic 10: Class variable (shared) vs instance variable (separate)
class Student:
    school = "ABC School"          # class variable: same fort all objects

    def __init__(self, name):
        self.name = name            # instance variable: defferent for each

s1 = Student("Rahul")
s2 = Student("Zoya")

print(s1.school, s2.school)         # Both share: ABC School ABC School
print(s1.name, s2.name)             # Unique names

Student.school = "XYZ School"       # change it through the class
print(s1.school, s2.school)         # XYZ School XYZ School

# Topic 11: class Concept: What happens inside __init__
class Car:
    def __init__(self, brand, color):
        # Python automatically passes the new empty object as 'self'
        self.brand = brand
        self.color = color

# Step 1: Empty object created -> Step 2: self passed -> Step 3: __init__ fills data
car1 = Car("Honda", "Red")

# Accessing the data stored inside car1
print(car1.brand, car1.color)

# Topic 12: Deep Concept: How self works behind the scenes
class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        # self points to the current object calling this method
        print(f"Hello, my name is {self.name}")

s1 = Student("Mangesh")
s2 = Student("Rahul")

# Both calls use the same method, but different 'self'
s1.greet()      # Here self is s1
s2.greet()      # Here self is s2


# Topic 13: __str__ controls what print(objects) shows
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} ({self.marks})"

s1 = Student("Rahul", 85)
print(s1)

# Topic 14: Deep concept: Method uses internal data via self
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        # No need to pass balance again; it's already inside self
        self.balance = self.balance + amount
        print(f"New balance: {self.balance}")

acc = BankAccount(1000)
acc.deposit(500)

# Topic 15: class variable and instance method to show laptop specs
class Laptop:
    brand_common = "Standard"
    def __init__(self, model, ram):
        self.model = model
        self.ram = ram

    def show_specs(self):
        print(f"{self.model} has {self.ram}GB RAM")

laptop1 = Laptop("hp Laptop", 16)
laptop2 = Laptop("Dell Laptop", 8)

print(laptop1.brand_common, laptop2.brand_common)

laptop1.show_specs()
laptop2.show_specs()

# Topic 16: BankAccount class with error handling
class BankAccount:
    def __init__(self, owner, balance=0):       # balance has a default value
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount

acc = BankAccount("Mangesh", 1000)
acc.deposit(500)

try:
    acc.withdraw(2000)
except ValueError as e:
    print(e)

acc.withdraw(300)
print(acc.balance)

# Q1 and Q2 add:... Class car with __init__ self
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    # Method to display car details
    def show(self):
        print(f"Brand: {self.brand}, Color: {self.color}")

# Creating two car objects
car1 = Car("Hyundai", "White")
car2 = Car("BMW", "Black")

# 1. Printing brand and color of both cars
print(car1.brand, car1.color)
print(car2.brand, car2.color)

print("-" * 20)     # Separator for clarity

# 2. Calling show() method on both cars
car1.show()
car2.show()

# Q3... Class rectangle with __init__ self
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Method to calculate and return area
    def area(self):
        return self.length * self.width

    # Method to calculate and return perimeter
    def perimeter(self):
        return 2 * (self.length + self.width)

# Creating a rectangle object (length = 5, width = 3)
rect = Rectangle(5, 3)

# Printing the returned values
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())

# Q4... class student with class variable (shared)
class Student:
    school = "ABC School"
    def __init__(self, name):
        self.name = name

s1 = Student("Rahul")
s2 = Student("Zoya")

print(s1.school, s2.school)

Student.school = "XYZ School"
print(s1.school, s2.school)

# Q5:... class Clicker with count
class Clicker:
    def __init__(self):
        self.count = 0

    # Method to increse count by 1
    def click(self):
        self.count += 1

    # Method to reset count back to 0
    def reset(self):
        self.count = 0

# Creating a clicker object
c = Clicker()

# Clicking 3 times
c.click()
c.click()
c.click()
print("Count after 3 clicks:", c.count)

# Resetting the count
c.reset()
print("Count after reset:", c.count)

# Q6:... class Student with instance variable
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} - {self.marks}"

s1 = Student("Rahul", 85)
print(s1)

# Q7:... BankAccount class with deposit(), withdraw and show_balance()
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    # Method to add money to the account
    def deposit(self, amount):
        self.balance += amount

    # Method to withdraw money with balance check
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount

    # Method to display the current balance
    def show_balance(self):
        print(f"Balance: {self.balance}")

# Starting account with 2000
acc = BankAccount(2000)

# Deposit 500 and withdraw 800
acc.deposit(500)
acc.withdraw(800)
acc.show_balance()

# Trying to withdraw 5000 with error handling
try:
    acc.withdraw(5000)
except ValueError as e:
    print(e)

# Q8:... Mini Project: Student result system
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Method to display student details
    def show(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

# Creating a list of 3 Student objects
students = [Student("Rahul", 85),Student("Amit", 80), Student("Zoya", 90)]
highest = -1
topper = None
total = 0

# Loop through each student object in the list
for s in students:
    s.show()

    # Update highest marks and topper object
    if s.marks > highest:
        highest = s.marks
        topper = s

    # Add current student's marks to total
    total += s.marks

# Calculate class average
average = total / len(students)

print(f"\nTopper: {topper.name} with {topper.marks} marks")
print(f"Average: {average}")
