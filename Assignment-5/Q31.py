# Assignment 5 - Question 31
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("vowels.txt", "w")
file.write("Python is an interesting language.")
file.close()

file = open("vowels.txt", "r")
text = file.read().lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count += 1
print("Number of vowels =", count)
file.close()
