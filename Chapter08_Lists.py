# Topic 1: Creating a List

fruits = ["Apple", "Banana", "Cherry", "Mango"]
print(fruits)

# Topic 2: Accessing lists from a List (Indexing)

fruits = ["Apple", "Banana", "Mango", "Cherry"]

print(fruits[0])
print(fruits[1])
print(fruits[2])

# Topic 3: Adding items to the end of the list

fruits = ["Apple", "Banana", "Mango", "Cherry"]
fruits.append("Orange")
print("Updated list:", fruits)

colors = ["Red", "Grean", "Blue"]
colors.append("Yello")
print("All colors:", colors)

# Topic 4: Removing items
fruits = ["apple", "banana", "cherry"]
fruits.remove("banana")
print("After remove:", fruits)
fruits.pop(0)
print("After pop:", fruits)
# topic 5: Length of a list

fruits = ["apple", "banana", "cherry"]
total_fruits = len(fruits)
print("Total fruits:", total_fruits)
# topic 6: Looping thruogh a list

fruits = ["apple", "banana", "cherry"]
print("My Fruits:")
for fruit in fruits:
    print("-", fruit)

# Topic 7: Sorting a list

names = ["Mangesh", "Amit", "Rahul", "Zoya"]
names.sort()

print("sorted names:", names)

citys = ["Azamgarh", "Lucknow", "Gorakhpur", "Meerut", "Varansasi"]
total_citys = len(citys)
print("Total citys:", total_citys)
citys.sort()
print("Sorted total citys:", citys)
