# Assignment 5 - Question 41
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

file_name = input("Enter file name: ")
if os.path.exists(file_name) and os.path.isfile(file_name):
    print("File exists.")
else:
    print("File does not exist.")
