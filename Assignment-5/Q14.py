# Assignment 5 - Question 14
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter text to save in file: ")
file = open("user_text.txt", "w")
file.write(text)
file.close()
print("Text saved.")
