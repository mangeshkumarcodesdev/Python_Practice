# Topic 1: Strings (str)
name = "Mangesh"
city = 'Azamgarh'          # single or double quotes both work
note = """This is a multi-line string"""  # triple quotes for many lines
print(type(name))

# Topic 2: Index and slicing (mean list)
word = "PYTHON"
print(word[0])
print(word[-1])
print(word[1:4])
print(word[::-1])
print(len(word))

# Topic 3: add and loop
first = "Mangesh"
last = "Kumar"
print(first + " " + last)
print("Ha" * 3)
age = 22
print("Age: " + str(age))   # number must be converted with str()

# Topic 4: Change case
text = "hello World"
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.swapcase())
# Topic 5: replace
msg = "    Hello    "
print(msg.strip())               # "hello" (space remove from both ends)
print("a-b-c".replace("-", ","))

# topic 6: Find and count
s = "banana"
print(s.count("a"))
print(s.find("n"))          # 2 (index of first match, 1 if not found)

# Topic 7: Checker (True/False)
print("1234".isdigit())
print("abc".isalpha())
print("abc123".isalnum())
print("abc 123".isalnum())
print("abc".islower())
text = "Python"
print(text.isalpha())
print(text.isalpha())
text = "    "
print(text.isspace())
text = "Hello World"
print(text.isspace())
a = ""
b = " "
c = "\t"
d = "\n"
e = "\""
print(a.isspace())
print(b.isspace())
print(c.isspace())
print(d.isspace())
print(e.isspace())

# Topic 8: split and join)
sentence = "I love Python"
words = sentence.split()
print(len(words))

print("-".join(words))
print("a,b,c".split(","))

text = "Apple-Banana-Mango"
result = text.split("-")
print(result)

# Topic 9: String on for loop
# count vowels in a word
count = 0
for ch in "education":
    if ch in "aeiou":
        count += 1
print(count)

# Topic 10: Spacial characters
print("Hello\nWorld")             # \n = new line character
print("Name:\tMangesh")           # \t = tab character
print("He said \"Hi\"")           # \" = a quote inside quotes
print(f"{first} is {age} years old")  # f-string

# Topic 11: Palindrome
# A palindrome reads the same forward and backward
word = "madam"
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

# Topic 12... startwith() function
text = "Python Programming"

print(text.startswith("Python"))
print(text.startswith("Java"))

# Topic 13... endseith() function
text =  "Python Programming"

print(text.endswith("Programming"))
print(text.endswith("Jawa"))

# Topic 14... islower() function
text = "hello python"
print(text.islower())
text = "Hello Pyrhon"
print(text.islower())
a = "python123"
print(a.islower())
b = "12345"
print(b.islower())

# Topic 15... isupper() function
text = "HELLO PYTHON"
print(text.isupper())
text = "Hello PYTHON"
print(text.isupper())
a = "PYTHON123"
b = "12345"
print(a.isupper())
print(b.isupper())
# Topic 16... istitle() function
a = "Hello Python"
b = "Hello python"
c = "Hello PYTHON"
d = "Python123 Is Fun"

print(a.istitle())
print(b.istitle())
print(c.istitle())
print(d.istitle())

# Topic 17... Method: center() function
word = "Python123"
result = word.center(12, "*")
print(result)
# Q1... Index and slicing
word = "Python"
print(word[0])
print(word[-1])
print(word[2:5])

# Q2... Chase changeble
name = "Mangesh"
print(name.upper())
print(name.lower())
print(name.title())

# Q3... Slicing
word = "Python"
print(word[::-1])

# Q4... Spaces remove and replace
text = "    hello world    "
text = text.strip()
text = text.replace("world", "Python")

print(text)

# Q5... Count characters
a = "programming"
print(a.count("m"))

print(a.find("gram"))

# Q6... split() function and len() function
text = "I love Python programming"

print(len(text.split()))
print(len(text))

# Q7... Count vowels in a word
count = 0
for ch in "Programming":
    if ch in "aeiou":
        count += 1
print(count)

# Q8... Palindrome checker
word = input("Enter your word: ").lower()

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")
