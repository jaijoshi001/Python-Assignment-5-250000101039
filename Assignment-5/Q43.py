# Assignment 5 - Question 43
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

old_name = "old_name.txt"
new_name = "new_name.txt"

file = open(old_name, "w")
file.write("This file will be renamed.")
file.close()

os.rename(old_name, new_name)
print("File renamed successfully.")
