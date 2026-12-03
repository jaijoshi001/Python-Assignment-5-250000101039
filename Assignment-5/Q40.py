# Assignment 5 - Question 40
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file1 = open("first.txt", "w")
file1.write("Content of first file.\n")
file1.close()

file2 = open("second.txt", "w")
file2.write("Content of second file.\n")
file2.close()

file1 = open("first.txt", "r")
text1 = file1.read()
file1.close()

file2 = open("second.txt", "r")
text2 = file2.read()
file2.close()

file3 = open("merged.txt", "w")
file3.write(text1 + text2)
file3.close()
print("Files merged successfully.")
