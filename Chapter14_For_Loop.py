# Structure 1: Basic For Loop with range()
for i in range(1, 6):
    print("Number:", i)

print("Loop finished!")

# Structure 2: For Loop with a List
colors = ["red", "Green", "Blue"]

for color in colors:
    print("I like", color)

# Structure 3: For Loop eith a Step
# range(start, stop, step)
for num in range(1, 10, 2):
    print("Odd Number:", num)

# Q1... Store the user names in a List variable
names = ["Amit", "Rahul", "Sita", "Gita"]

for name in names:
    print("Hello", name)

# 4. "number" take each value one by one
for number in range(1, 6):
    print(number)

for n in range(1, 4):
    print(n * 2)

# 5. countdown from 5 to 1
for n in range(5, 0, -1):
    print(n)
print("Go!")

# 6. Table of 5
for i in range(1, 11):
    print(5, "x", i, "=", 5 * i)

# 7. Sum of numbers from 1 to 10
total = 0                # start BEFORE the loop
for i in range(1, 11):
    total += n
print("Sum =", total)
 
# 8. Loop over each item of a tuple
for day in ("Mon", "Tue", "Wed"):
    print(day)

# 9. Loop over each character of a strint
for letter in "Hi!":
    print(letter)   # H, then i, then !

# 10. len() works on strings too
print(len("apple"))

# 11. Print even numbers from 1 to 10 (two ways)
# Way 1: use if
for n in range(1, 11):
    if n % 2 == 0:
        print(n)

# way 2: use range with step 2 (shorter)
for n in range(2, 11, 2):
    print(n)

# 12. count numbers from 1 to 30 divisible by 4
count = 0
for n in range(1, 31):
    if n % 4 == 0:
        count += 1
print("Count:", count)
 
# 13. break: stop the loop completely
for n in range(1, 10):
    if n == 4:
        break
    print(n)

# 14. continue: skip only this round
for n in range(1, 6):
    if n == 3:
        continue
    print(n)

# 15. else runs only if the loop finished WITHOUT break
for fruit in ("Apple", "Banana", "Mango"):
    if fruit == "Grapes":
        print("Found grapes")
        break
else:
    print("Grapes not found")     # this runs

# 16. Nested for
# Star triangle with 3 rows
for row in range(1, 4):      # Outer Loop (row)
    # loop
    for col in range(1, row + 1):
        # Inner loop (col)
        print("*", end=" ")       # end=" " stays on the same line
    print()                       # go to the next line
    
# Q1... Print the count numbers from 1 to 10
for i in range(1, 11):
    print("Numbers:", i)
print("Loop finished")

# Q2... Countdown from 10 to 1
for n in range(10, 0, -1):
    print(n)
print("Go!")

# Q3... Table of 7
for i in range(1, 11):
    print(7, "x", i, "=", 7 * i)

# Q4... Calculate the sum of numbers from 1 to 100
total = 0
for num in range(1, 101):
    total = total + num

print("Sum:", total)

# Q5... Print even numbers from 1 to 20 (two ways)
# Way 1: use if
for n in range(1, 21):
    if n % 2 == 0:
        print(n)

# Way 2: use range with step 2(shorter), range(start, stop, step)
for n in range(2, 21, 2):
    print(n)

# Q6... Count numbers divisible by 7 from 1 to 50
count = 0
for num in range(1, 51):
    if num % 7 == 0:
        count = count + 1
print("Total count:", count)

# Q7... Print each fruit with its length
fruits = ("Apple", "Banana", "Mango")
for fruit in fruits:
    print(fruit, len(fruit)) 

# Q8... Star triangle with 4 rows (nested for)
for row in range(1, 5):             # Outer loop: row
    for col in range(1, row + 1):   # inner loop: stars in this row 
        print("*", end=" ")         # end=" " stays on the same line
    print()                         # go to the next line
