# Assignment 5 - Question 50
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

file_name = "temporary.txt"

file = open(file_name, "w")
file.write("This file is created, written and read by the program.")
file.close()

file = open(file_name, "r")
print("File content:", file.read())
file.close()

if os.path.exists(file_name):
    os.remove(file_name)
    print("File closed and deleted successfully.")
