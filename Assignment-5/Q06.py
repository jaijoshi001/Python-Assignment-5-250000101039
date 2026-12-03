# Assignment 5 - Question 06
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Python file handling")
file.close()

file = open("sample.txt", "r")
content = file.read()
print("Total characters =", len(content))
file.close()
