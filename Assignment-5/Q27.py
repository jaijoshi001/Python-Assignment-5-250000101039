# Assignment 5 - Question 27
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("pointer.txt", "w")
file.write("Hello Python")
file.close()

file = open("pointer.txt", "r")
print("Position at start:", file.tell())
file.read(5)
print("Position after reading 5 characters:", file.tell())
file.close()
