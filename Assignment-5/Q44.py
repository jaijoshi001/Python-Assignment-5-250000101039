# Assignment 5 - Question 44
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

file_name = "delete_me.txt"
file = open(file_name, "w")
file.write("This file will be deleted.")
file.close()

if os.path.exists(file_name):
    os.remove(file_name)
    print("File deleted.")
else:
    print("File not found.")
