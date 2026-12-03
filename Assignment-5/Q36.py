# Assignment 5 - Question 36
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("longest.txt", "w")
file.write("Python programming is easy to learn.")
file.close()

file = open("longest.txt", "r")
words = file.read().split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest word =", longest)
file.close()
