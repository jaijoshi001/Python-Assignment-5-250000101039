# Assignment 5 - Question 48
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

file_name = "size_demo.txt"
file = open(file_name, "w")
file.write("Checking file size.")
file.close()

print("Path exists:", os.path.exists(file_name))
print("File size:", os.path.getsize(file_name), "bytes")
