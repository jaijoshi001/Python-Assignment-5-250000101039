# Assignment 5 - Question 38
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("lowercase.txt", "w")
file.write("python is easy.")
file.close()

source = open("lowercase.txt", "r")
text = source.read()
source.close()

destination = open("uppercase.txt", "w")
destination.write(text.upper())
destination.close()
print("Uppercase content saved in another file.")
