# Assignment 5 - Question 32
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("cases.txt", "w")
file.write("Python Is FUN 123")
file.close()

file = open("cases.txt", "r")
text = file.read()
upper = lower = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase letters =", upper)
print("Lowercase letters =", lower)
file.close()
