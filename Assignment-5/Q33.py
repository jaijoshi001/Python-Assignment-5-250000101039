# Assignment 5 - Question 33
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("characters.txt", "w")
file.write("Hello Python! 123")
file.close()

file = open("characters.txt", "r")
text = file.read()
digits = special = 0
for ch in text:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special += 1
print("Digits =", digits)
print("Special characters =", special)
file.close()
