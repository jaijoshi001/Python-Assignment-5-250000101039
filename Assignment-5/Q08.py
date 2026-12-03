# Assignment 5 - Question 08
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Python is easy and Python is useful.")
file.close()

file = open("sample.txt", "r")
content = file.read()
words = content.split()
print("Total words =", len(words))
file.close()
