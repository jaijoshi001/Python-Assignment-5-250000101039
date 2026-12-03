# Assignment 5 - Question 23
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("append_mode.txt", "w")
file.write("First line.")
file.close()

file = open("append_mode.txt", "a")
file.write("\nSecond line added.")
file.close()
print("Data appended.")
