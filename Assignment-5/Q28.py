# Assignment 5 - Question 28
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("seek_demo.txt", "w")
file.write("Python Programming")
file.close()

file = open("seek_demo.txt", "r")
file.seek(7)
print("Text after position 7:", file.read())
file.close()
