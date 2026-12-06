 # Topic 1: Creating a List

fruits = ["Apple", "Banana", "Cherry", "Mango"]
print(fruits)

# Topic 2: Accessing items from a List (Indexing)

fruits = ["Apple", "Banana", "Mango", "Cherry"]

print(fruits[0])
print(fruits[1])
print(fruits[2])

# Topic 3: Adding items to the end of the list

fruits = ["Apple", "Banana", "Mango", "Cherry"]
fruits.append("Orange")
print("Updated list:", fruits)

colors = ["Red", "Green", "Blue"]
colors.append("Yellow")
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

cities = ["Azamgarh", "Lucknow", "Gorakhpur", "Meerut", "Varansasi"]
total_cities = len(cities)
print("Total cities:", total_cities)
cities.sort()
print("Sorted total cities:", cities)

# Topic 8: Creating a list
fruits = ["apple", "banana", "mango"]
numbers = [10, 20, 30, 40]
mixed = ["Mangesh", 22, 5.6, True]
empty = []

print(fruits)
print(type(fruits))

# Topic 9: Index and slicing
fruits = ["apple", "banana", "mango", "orange"]
print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
print(len(fruits))

# Topic 10: Mutable
fruits = ["apple", "banana", "mango"]
fruits[0] = "grapes"
print(fruits)

# Topic 11: Item add
fruits = ["apple", "banana"]

fruits.append("mango")         # add at the END
print(fruits)

fruits.insert(1, "grapes")     # add at position 1
print(fruits)

fruits.extend(["kiwi", "pear"])  # add many items
print(fruits)

# Topic 12: Item remove
fruits = ["apple", "banana", "mamgo", "banana"]

fruits.remove("banana")    # remove the FIRST banana
print(fruits)

last = fruits.pop()        # remove and returns the last item
print(last)                # banana

fruits.pop(0)              # remove the item at index 0
print(fruits)

del fruits[0]              # delete by index
fruits.clear()             # empty the whole list

# Topic 13: Built-in Methods and Functions
nums = [5, 3, 5, 8, 5]
print(nums.count(5))
print(nums.index(8))
print(8 in nums)
print(max(nums), min(nums), sum(nums))

# Topic 14: Sort and reverse
nums = [5, 2, 9, 1]

# 1. Sort()- Ascending Order
nums.sort()           # Changes the list itself
print(nums)

# 2. Sort(reverse=True)- Descending Order
nums.sort(reverse=True) 
print(nums)

# 3. reverse()- Current Order
nums.reverse()        # just flips the order
print(nums)

# Topic 15: Iterating Through a List Using a For Loop
fruits = ["apple", "banana", "mango"]

# Way 1: go through each item
for fruit in fruits:
    print(fruit)

# Way 2: use index with range and len
for i in range(len(fruits)):        # Ascending List Element Using Index and For Loop
    print(i, fruits[i])

# Topic 16: Collect even numbers into a new list
nums = [1, 2, 3 , 4, 5, 6]
evens = []                 # Start with an empty list
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print(evens)

# Topic 17: Mutable (List Aliasing and copying)
a = [1, 2, 3]
b = a            # NOT a copy, both names point to the SAME list
b.append(4)
print(a)         # [1, 2, 3, 4] a also changed!

c = a.copy()     # a real copy
c.append(5)
print(a)         # [1, 2, 3, 4] a stays the same
print(c)

# topic 18: Nested list
matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix[1])
print(matrix[1][0])

# Q1... Index and slicing
nums = [10, 20, 30, 40, 50]
print(nums[0])
print(nums[-1])
print(nums[1:4])

# Q2... Add 60 with append, then remove 20
nums = [10, 20, 30, 40, 50]
nums.append(60)
print(nums)
nums.remove(20)
print(nums)

# Q3... len, max, min, sum
a = [10, 20, 30, 40, 50]
print(len(a))
print(max(a))
print(min(a))
print(sum(a))

# Q4... Sort()
nums = [5, 2, 9, 1, 7]
nums.sort()
print(nums)

# Q5... list with for loop
items = [5, 2, 9, 1, 7]
for item in items:
    print(item)

# Q6... list with for loop and sum
nums = [5, 2, 9, 1, 7]
total = 0
for num in nums:
    total = total + num

print("Total:", total)

# Q7... collect even numbers into a new list
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print(evens)

# Q8... append and copying
a = [1, 2, 3]
b = a
b.append(4)
print(a)

c = a.copy()
c.append(5)
print(c)
