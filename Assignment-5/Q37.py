# Assignment 5 - Question 37
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("starts.txt", "w")
file.write("Apple is red.\nBanana is yellow.\nAvocado is green.\n")
file.close()

ch = input("Enter starting character: ")
file = open("starts.txt", "r")
for line in file:
    if line.startswith(ch):
        print(line, end="")
file.close()
