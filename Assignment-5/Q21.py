# Assignment 5 - Question 21
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("read_mode.txt", "w")
file.write("This file is opened in read mode.")
file.close()

file = open("read_mode.txt", "r")
print(file.read())
file.close()
