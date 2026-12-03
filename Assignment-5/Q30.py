# Assignment 5 - Question 30
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("close_demo.txt", "w")
file.write("Testing close function")
file.close()
print("Is file closed?", file.closed)
