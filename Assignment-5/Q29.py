# Assignment 5 - Question 29
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("position.txt", "w")
file.write("ABCDEFGHIJ")
file.close()

file = open("position.txt", "r")
file.seek(4)
print(file.read())
file.close()
