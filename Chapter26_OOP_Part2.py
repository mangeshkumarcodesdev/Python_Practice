# Topic 1: class Vehicles with class Car(Vehicle) inheritance
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} engine started.")

# Car inherits everithing from Vehicle
class Car(Vehicle):
    def honk(self):
        print(f"{self.brand} says Beep Beep!")

c = Car("Tata")
c.start()       # Inherited from Vehicle
c.honk()        # Car's own method

# topic 2: Simple inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

# Dog ia a child of Animal
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d1 = Dog()
d1.eat()        # comes from the parent class
d1.bark()       # own method of the child class


        
# Topic 3: Basic Inheritance
# Parent class
class Animal:
    def speak(self):
        print("Animal makes a sound.")

# Child Class inherits from Animal
class Dog(Animal):
    def wag_tail(self):
        print("Dog wags its tail.")

# Create object of child Class
d = Dog()

# Child can use its own method AND parent's method
d.speak()       # Inherited from Animal
d.wag_tail()    # Own method of dog

# Topic 4: Using super() to call the parent __init__
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)      # parent saves the name
        self.course = course        # child saves the course

    def show(self):
        print(f"{self.name} - {self.course}")

s1 = Student("Mangesh", "ADCA")
s1.show()

# Topic 5: Using __init__ with super()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# child Class inheriting from Person
class Student(Person):
    def __init__(self, name, age, course):
        # Call parent's __init__ to set name and age
        super().__init__(name, age)

        # Set child-specific attribute
        self.course = course

    def show_details(self):
        print(f"{self.name} ({self.age}) is studying {self.course}")

# Create object of Student
s1 = Student("Mangesh", 22, "Python")

# Access inherited attributes AND own attribute
print("Name:", s1.name)
print("Age:", s1.age)
s1.show_details()

# Topic 6: Checking object relationship
s1 = Student("Mangesh", 22, "Python")

# Is s1 an instance of Student?
print(isinstance(s1, Student))

# Is s1 also an instance of Person (Parent)?
print(isinstance(s1, Person))

# Is s1 an instance of Dog?
print(isinstance(s1, int))

# Topic 7: Method Overriding
class Animal:
    def speak(self):
        print("Some generic animal sound")

class Cat(Animal):
    # Override the parent's speak method
    def speak(self):
        print("Meow! Meow!")

# Create objects
a = Animal()
c = Cat()
a.speak()       # Calls Animal's method
c.speak()       # Calls Cat's overridden method

# Topic 8: Parent class Employee
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

# child class inheriting from Employee
class Manager(Employee):
    def __init__(self, name, salary, department):
        # Call parent's __init__ to set name and salary
        super().__init__(name, salary)

        # Set child-specific attribute
        self.department = department

    # Method to display manager details
    def show_info(self):
        print(f"Manager {self.name} earns {self.salary} in {self.department}")

# Creating a Manager Object
m1 = Manager("Amit", 60000, "IT")

# Calling show_info() method
m1.show_info()

# Q1:... Simple inheritance
class Vehicle:
    def start(self):
        print("Vehicle started")

# child class inherits start() from Vehicle
class Bike(Vehicle):
    def ride(self):
        print("Bike is running")
        
# Create two objects
v1 = Vehicle()
b1 = Bike()


# Q1: Calling a start object
v1.start()
b1.start()

# Q2: ride() belongs only to bike
b1.ride()

# Q3:... Employee class with Manager
class Employee:
    def __init__(self, name):
        self.name = name

# child class inheriting from Employee
class Manager(Employee):
    def __init__(self, name, department):
        # Call parent's __init__ to set name
        super().__init__(name)
        
        # Set child-specific attribute
        self.department = department

    # Method to display manager details
    def show_info(self):
        print(f"Manager {self.name} in {self.department}")

# Creating a Manager Object
m1 = Manager("Amit", "IT")

# Calling show_info() method
m1.show_info()

# Q4:... Shape class with inheritance
class Shape:
    def __init__(self, color):
        self.color = color

class Square(Shape):
    def __init__(self, color, side):
        # Call Parent class __init__ to set color
        super().__init__(color)
        self.side = side

    # Method to calculate and return the area of the square
    def area(self):
        return self.side * self.side

# Creating a Square object
sq = Square("Red", 4)

# Printing color and area
print("Color:", sq.color)
print("Area:", sq.area())

# Topic 9: Method overriding
class Bird:
    def sound(self):
        print("Bird makes a sound")

class Parrot(Bird):
    # same method name, new word
    def sound(self):
        print("Parrot says Hello")

b = Bird()
p = Parrot()
b.sound()
p.sound()

# Topic 10: Polymorphism with a loop
class Cow:
    def sound(self):
        print("Cow says Moo")

class Cat:
    def sound(self):
        print("Cat says Meow")

# one line of code works for both objects
for animal in [Cow(), Cat()]:
    animal.sound()
    
# Q5:... Print len with list
print(len("Mangesh"))       # 7
print(len([10, 20, 30]))    # 3

# Q6:... Teacher and Doctor class in work() method
class Teacher:
    def work(self):
        print("Teacher teaches")

class Doctor:
    def work(self):
        print("Doctor treats patients")

# Creating objects of both classes
t = Teacher()
d = Doctor()

# Calling work()on both objects
t.work()
d.work()

# Q7:... for loop from work()
class Teacher:
    def work(self):
        print("Teacher teaches")

class Doctor:
    def work(self):
        print("Doctor treats patients")

# Putting both objects in a list
people = [Teacher(), Doctor()]

# Calling work() for each object using a for loop
for person in people:
    person.work()

# Q8:... Payment, UPI, and Cash classes (Method Overriding and pass)
class Payment:
    def pay(self):
        print("Payment done")

class UPI(Payment):
    # Overriding Parent's pay() method
    def pay(self):
        print("Paid by UPI")

class Cash(Payment):
    # Empty child class inheriting everything from Payment
    pass

# Creating objects of both child classes
u = UPI()
c = Cash()

# Calling pay() on both objects
u.pay()
c.pay()
