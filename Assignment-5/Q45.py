# Assignment 5 - Question 45
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

folder_name = "MyNewFolder"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Directory created.")
else:
    print("Directory already exists.")
