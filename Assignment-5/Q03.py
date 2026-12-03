# Assignment 5 - Question 03
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Python programming is easy to learn.")
file.close()

file = open("sample.txt", "r")
print(file.read(10))
file.close()
