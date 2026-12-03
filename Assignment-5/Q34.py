# Assignment 5 - Question 34
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("words.txt", "w")
file.write("Python is easy. Python is useful.")
file.close()

word = input("Enter word: ")
file = open("words.txt", "r")
text = file.read().lower()
count = text.split().count(word.lower())
print("Occurrences =", count)
file.close()
