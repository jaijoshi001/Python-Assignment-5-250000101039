# Assignment 5 - Question 42
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

file_name = "info_demo.txt"
file = open(file_name, "w")
file.write("File information example.")
file.close()

print("File name:", os.path.basename(file_name))
print("File size:", os.path.getsize(file_name), "bytes")
print("Absolute path:", os.path.abspath(file_name))
