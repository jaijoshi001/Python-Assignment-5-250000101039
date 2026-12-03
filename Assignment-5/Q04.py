# Assignment 5 - Question 04
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line")
file.close()

file = open("sample.txt", "r")
line = file.readline()
while line:
    print(line, end="")
    line = file.readline()
file.close()
