# Assignment 5 - Question 05
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Apple\nBanana\nMango\n")
file.close()

file = open("sample.txt", "r")
lines = file.readlines()
print(lines)
file.close()
