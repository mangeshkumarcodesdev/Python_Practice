# topic 1: Nested List
student_marks = [["Amit", 85, 90], ["Rahul", 78, 88], ["Sita", 92, 95]]

print("All data:", student_marks)
print("First Student:", student_marks[0])
print("Amit's second subject marks:", student_marks[0][2])

# Topic 2: List Comprehension (One-line For Loop)
squares_old = []
for x in range(1, 6):
    squares_old.append(x * x)

squares_new = [x * x for x in range(1, 6)]

print("Using shortcut:", squares_new)

# Q1... List Comprehension (One-line For Loop)
square_new = [x * x * x for x in range(1, 11)]
print("Using shortcut:", square_new)

# Topic 3: Insert and Reverse
fruits = ["Apple", "Banana", "Cherry"]

# Insert
fruits.insert(1, "Mango")
print("After Insert:", fruits)

# Reverse
fruits.reverse()
print("After Reverse:", fruits)
