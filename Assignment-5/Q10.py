# Assignment 5 - Question 10
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line\n")
file.close()

file = open("sample.txt", "r")
lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
file.close()
