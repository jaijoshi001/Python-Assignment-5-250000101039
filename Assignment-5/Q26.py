# Assignment 5 - Question 26
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("aplus.txt", "w")
file.write("First line.")
file.close()

file = open("aplus.txt", "a+")
file.write("\nSecond line.")
file.seek(0)
print(file.read())
file.close()
