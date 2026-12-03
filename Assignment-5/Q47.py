# Assignment 5 - Question 47
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

path = input("Enter a path: ")
if os.path.isfile(path):
    print("It is a file.")
elif os.path.isdir(path):
    print("It is a directory.")
else:
    print("Path does not exist.")
