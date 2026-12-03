# Assignment 5 - Question 49
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

old_name = "old_text.txt"
new_name = "new_text.txt"

file = open(old_name, "w")
file.write("This is the renamed text file.")
file.close()

os.rename(old_name, new_name)

file = open(new_name, "r")
print(file.read())
file.close()
