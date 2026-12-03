# Assignment 5 - Question 15
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("notes.txt", "a")
text = input("Enter additional text: ")
file.write("\n" + text)
file.close()
print("Text appended.")
