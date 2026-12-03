# Assignment 5 - Question 12
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

names = ["Aman", "Jai", "Riya", "Karan", "Neha"]
file = open("students.txt", "w")
for name in names:
    file.write(name + "\n")
file.close()
print("Student names saved.")
