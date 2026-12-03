# Assignment 5 - Question 01
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Welcome to Python file handling.")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()
