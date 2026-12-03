# Assignment 5 - Question 46
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os

folder_name = input("Enter directory path (press Enter for current folder): ")
if folder_name == "":
    folder_name = "."

if os.path.isdir(folder_name):
    for name in os.listdir(folder_name):
        print(name)
else:
    print("Directory does not exist.")
