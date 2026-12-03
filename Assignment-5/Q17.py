# Assignment 5 - Question 17
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("source.txt", "w")
file.write("This is the original file.")
file.close()

source = open("source.txt", "r")
content = source.read()
source.close()

destination = open("copy.txt", "w")
destination.write(content)
destination.close()
print("File copied successfully.")
