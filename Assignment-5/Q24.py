# Assignment 5 - Question 24
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("rplus.txt", "w")
file.write("Hello Python")
file.close()

file = open("rplus.txt", "r+")
print("Original:", file.read())
file.seek(0)
file.write("Hi")
file.seek(0)
print("Updated:", file.read())
file.close()
