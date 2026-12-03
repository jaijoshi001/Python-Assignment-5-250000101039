# Assignment 5 - Question 39
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("reverse_source.txt", "w")
file.write("Python")
file.close()

source = open("reverse_source.txt", "r")
text = source.read()
source.close()

destination = open("reverse_output.txt", "w")
destination.write(text[::-1])
destination.close()
print("Reversed content saved.")
