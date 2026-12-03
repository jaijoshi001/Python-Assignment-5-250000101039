# Assignment 5 - Question 13
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

lines = ["Python\n", "is easy\n", "to learn\n"]
file = open("lines.txt", "w")
file.writelines(lines)
file.close()
print("Lines written successfully.")
