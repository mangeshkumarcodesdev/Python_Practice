# Chapter 20: Dictionaries

# Topic 1: Creating a dictionary (key: value pairs)
student = {"name": "Mangesh", "age": 22, "city": "azamgarh"}
print(student)
print(type(student))

# Topic 2: Accessing values by key
print(student["name"])
print(student.get("age"))
print(student.get("phone"))         # None, no error for a missing key
print(student.get("phone", "N/A"))  # N/A, our own default value

# Topic 3: Adding and updating items
student["phone"] = "9999"            # new key is added
student["age"] = 23                  # existing key os updated
student.update({"city": "Delhi", "grade": "A"})   # many at once

# topic 4: Removing items
student.pop("phone")                 # remove the key and returns its value
del student["grade"]                 # remove the key
print(student)
student.clear()                      # empty the dictionary
print(student)

# Topic 5: Keys, values and items
d = {"a": 1, "b": 2, "c": 3}
print(list(d.keys()))
print(list(d.values()))
print(list(d.items()))
print(len(d))
print("a" in d)                     # True, check keys only
print(2 in d.values())               # True, check values

# Topic 6: Looping through a dictionary
for key in d:                       # loop over keys
    print(key, d[key])

for key, value in d.items():        # keys and values together
    print(key, "->", value)

for value in d.values():            # only values
    print(value)

# Topic 7: Counting letters in a word
word = "banana"
count = {}                          # start with an empty dictionary
for ch in word:
    if ch in count:
        count[ch] += 1              # seen befor. add 1
    else:
        count[ch] = 1               # first time start at 1
print(count)                        # {'b': 1, 'a':3, 'n': 2}

# Topic 8: List and dictionary inside a dictionary
data = {"name": "Mangesh", "skills": ["Python", "Git"], "address": {"city": "Azamgarh", "state": "UP"}}
print(data["skills"][0])
print(data["address"]["city"])

# Topic 9: Making a dictionary from tow lists
names = ["Amit", "Rahul", "Zoya"]
marks = [85, 72, 90]
result = dict(zip(names, marks))
print(result)

# Topic 10: Dictionary copy
a = {"x": 1}
b = a                 # NOT a copy, both names point to the same dictionary
b["x"] = 99
print(a)              # {'x': 99}, a also changed
c = a.copy()          # a real copy
c["x"] = 5
print(a)              # {'x': 99}, a stays the same

# Q1:... Creating a dictionary
student = {"name": "Rahul", "age": 23, "city": "Lucknow"}
print(student["name"])
print(student["age"])
print(student["city"])

# Q2:... Adding
student["phone"] = "9090"
student["age"] = 24

# Q3:... Accessing value by keys
print(student.get("email", "Not given"))

# Q4:... keys, values and items
x = {"a": 1, "b": 2, "c": 3}
print(list(x.keys()))
print(list(x.values()))
print(list(x.items()))

# Q5:... Looping through a dictionary
for key in x:                       # loops over keys
    print(key, x[key])

for key, value in x.items():        # keys and values together
    print(key, "->", value)

# Q6:... Removing items
x.pop("b")
print(x)
print("b" in x)

# Q7:... Counting letters in a word
word = "mississippi"
count = {}
for char in word:
    if char in count:
        count[char] += 1
    else:
        count[char] = 1
print(count)

# Q8:... Making a dictionary from two lists
names = ["Amit", "Rahul", "Zoya"]
marks = [85, 72, 90]
result = dict(zip(names, marks))
print(result)
# Find the student with the highest marks
topper = max(result, key=result.get)
print(topper)
# Same task using a loop
highest = 0
topper = ""
for name, mark in result.items():
    if mark > highest:
        highest = mark
        topper = name
print(topper, highest)
