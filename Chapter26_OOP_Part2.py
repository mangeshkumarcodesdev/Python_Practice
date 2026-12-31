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

# Topic 3:... Encapsulation
# Topic 1: Private variable
class Account:
    def __init__(self, balance):
        self.__balance = balance        # private variable

    def show_balance(self):
        print("Balance:", self.__balance)

a1 = Account(1000)
a1.show_balance()
# print(a1.__balance)       # this line gives attributeError

# Topic 2: Private variable using double underscore
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # Publice variable
        self.__balance = balance    # Private variable (starts with __)

    def show_balance(self):
        # Private variable is accessible inside the class
        print("Current balance:", self.__balance)

# Create object
acc = BankAccount("Mangesh", 1000)

# Public variable can be accessed directly
print("Owner:", acc.owner)

# Private variable cannot be accessed directly
# print(acc.__balance)  # This will raise AttributeError

# Use the class method instead
acc.show_balance()
 
# Topic 3:... Getter and Setter with validation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance        # private variable
    # Getter: safe way to read balance
    def get_balance(self):
        return self.__balance

    # Setter: safe way to update balance with rule
    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Invalid amount! Deposit must be positive.")

# Create object
acc = BankAccount(1000)

# Read using getter
print("Balance:", acc.get_balance())

# Update using safe method (valid and invalid examples)
acc.deposit(500)        # Valid
acc.deposit(-200)       # Blocked by validation rule

# Topic 4: Getter and setter
class Person:
    def __init__(self, age):
        self.__age = age

    # getter: returns the value
    def get_age(self):
        return self.__age

    # setter: changes the value only if it is valid
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")

p1 = Person(22)
print(p1.get_age())
p1.set_age(23)
print(p1.get_age())
p1.set_age(-5)
print(p1.get_age())

# Q9, Q10, Q11:... Mobile class name method of Private variable
class Mobile:
    def __init__(self, price):
        # Double underscore (__) makes __price a private attribute
        self.__price = price

    def show_price(self):
        # Private attributes can be accessed inside class methods
        print("Mobile price is:", self.__price)

    # getter: return the value
    def get_price(self):
        # Returns the private price so it can be used outside the class
        return self.__price
    
    def set_price(self, price):
        # Update price only if it is greater than 0
        if price > 0:
            self.__price = price
        else:
            print("Invalid price")
            
# Create an object of the Mobile class
m1 = Mobile(15000)
print("Initial price:", m1.get_price())

# Valid update (greater than 0)
m1.set_price(18000)
print("Updated price:", m1.get_price())

# Invalid update (0 or negative)
m1.set_price(-500)
print("Print after invalid update:", m1.get_price())

# Access the private price through the public method
m1.show_price()

# Direct access from outside the class will raise an AttributeError:
# print(m1.__price)

# Option 1: Store the returned value in a variable and print it
price = m1.get_price()
print("Returned price:", price)

# Option 2: Print the returned value directly
print(m1.get_price())

# Q 12:... Method of Encapsulation
class Wallet:
    def __init__(self):
        # Private attribute initialized with 500
        self.__money = 500

    def spend(self, amount):
        # Deduct money only if enough balance is available
        if amount <= self.__money:
            self.__money -= amount
        else:
            print("Not enough money")

    def get_money(self):
        # Return the remaining private balance
        return self.__money

# Create a Wallet object
w = Wallet()

# First spend: 200 is available, so balance becomes 300
w.spend(200)

# Second spend: 400 is more than remaining 300, so it prints an error massage
w.spend(400)

# Print the final remaining balance
print(w.get_money())
