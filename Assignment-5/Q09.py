# Assignment 5 - Question 09
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "w")
file.write("Python is simple.\nJava is popular.\nPython is useful.")
file.close()

word = input("Enter word to search: ")
file = open("sample.txt", "r")
for line in file:
    if word.lower() in line.lower():
        print(line, end="")
file.close()
