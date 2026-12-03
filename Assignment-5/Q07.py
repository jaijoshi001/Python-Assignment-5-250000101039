# Assignment 5 - Question 07
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line\n")
file.close()

file = open("sample.txt", "r")
lines = file.readlines()
print("Total lines =", len(lines))
file.close()
