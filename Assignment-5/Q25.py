# Assignment 5 - Question 25
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("wplus.txt", "w+")
file.write("Python programming")
file.seek(0)
print(file.read())
file.close()
