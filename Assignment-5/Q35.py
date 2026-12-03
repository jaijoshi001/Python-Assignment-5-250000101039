# Assignment 5 - Question 35
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("search.txt", "w")
file.write("Python programming is easy.")
file.close()

word = input("Enter word to search: ")
file = open("search.txt", "r")
text = file.read()
file.close()
if word.lower() in text.lower().split():
    print("Word exists in file.")
else:
    print("Word does not exist.")
