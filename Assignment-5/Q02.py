# Assignment 5 - Question 02
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("This is a sample text file.")
file.close()

file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()
