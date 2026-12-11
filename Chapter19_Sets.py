# Create a set with duplicate values
numbers = {10, 20, 30, 20, 40, 10}

# print the set
print(numbers)

my_set = set()
print(type(my_set))

# Topic 1: Creating a set (duplicates are removed automatically)
fruits = {"apple", "banana", "mango", "apple"}
print(fruits)              # "apple" appears only once, the order may differ
print(type(fruits))

# Topic 2: Empty set vs empty dictionary
empty_dict = {}        # this is a dictionary, NOT a set
empty_set = set()      # this is the correct way to make an empty set
print(type(empty_dict))
print(type(empty_set))

# Topic 3: Adding items
numbers = {1, 2, 3}
numbers.add(4)         # add one item
numbers.update([5, 6, 7])  # add many items at once
print(numbers)
# Create a set of fruits
fruits = {"Apple", "Banana", "Mango"}
fruits.add("Orange")   # Add a new fruit to the set
fruits.update(["Banana", "Orange", "Apple", "Kiwi"])   # Add multiple fruits using a list
print(fruits)          # Print the updated set

# Create a set of numbers
numbers = {10, 20, 30}
numbers.add(20)        # Add an existing element to the set
print(numbers)         # Print the set

# Create a set of programming languages
languages = {"Python", "Java"}
languages.add("C++")    # Add a new language
languages.add("Python") # Add an existing language
print(languages)        # Print the set

# Topic 4: Removing items
numbers.discard(10)    # no error if the item is missing
print(numbers)
numbers.clear()        # remove everything
print(numbers)

# Topic 5: Length, membership and built-in functions
scores = {10, 20, 30}
print(len(scores))
print(20 in scores)
print(max(scores), min(scores), sum(scores))

# Topic 6: Looping through a set (order is not guaranteed)
for item in scores:
    print(item)

# Topic 7: Remove duplicates from a list
nums = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(nums))      # list -> set -> list
print(unique)
print(len(unique))

# Topic 8: Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(set_a | set_b)      # union: all items, no duplicates ->
print(set_a & set_b)      # intersection: common items ->
print(set_a - set_b)      # difference: in set_a but not in set_b ->
print(set_a ^ set_b)      # symmetric difference: not common ->

# Topic 9: Subset and superset checks
small = {1, 2}
big = {1, 2, 3}
print(small.issubset(big))      # True: every item of small is in big
print(big.issuperset(small))
print(small.isdisjoint({7}))    # True: nothing in common

# Topic 10: Unique letters in a word
word = "programming"
letters = set(word)
print(letters)            # order may differ
print(len(letters))

# Q1:... Create a set with duplicate value
nums = {1, 2, 3, 2, 1}
print(nums)           # Print the set

# Q2:... add and remove
nums.add(10)
nums.remove(2)
print(nums)

# Q3:... set and dictionary type
print(type({}))
print(type(set()))

# Q4:... Create a set with duplicate value
numbers = [1, 2, 2, 3, 3, 3, 4]
print(set(numbers))

# Q5:... set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)             # union: all items, no duplicates
print(a & b)             # intersection: common items
print(a - b)             # difference: in a but not in b

# Q6:... Check the set a of value 5
print(5 in a)

# Q7:... Unique letters in a word
word = "mississippi"
letters = set(word)
print(letters)
print(len(letters))

# Q8: Method 1... Find common fruits and fruits only in the first list
fruits1 = ["apple", "banana", "mango"]
fruits2 = ["banana", "grapes", "mango"]

# Convert lists to set
set1 = set(fruits1)
set2 = set(fruits2)

# Common fruits (intersection)
print("common:", set1 & set2)

# Only in the first list (difference)
print("Only in first:", set1 - set2)

# Method 2:... with a for loop and if (without sets)
common = []
only_first = []
for fruit in fruits1:
    if fruit in fruits2:
        common.append(fruit)
    else:
        only_first.append(fruit)
print(common)
print(only_first)

# Q1:...Find common colors and colors only in the first list
colors1 = ["red", "green", "blue"]
colors2 = ["green", "yellow"]

# Convert lists to set
set1 = set(colors1)
set2 = set(colors2)

# Common colors (intersection)
print("common:", set1 & set2)

# Only in the first and second list (difference)
print("Only in first:", set1 - set2)

print("Only in second:", set2 - set1)
