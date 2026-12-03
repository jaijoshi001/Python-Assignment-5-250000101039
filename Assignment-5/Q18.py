# Assignment 5 - Question 18
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

file = open("student_details.txt", "w")
file.write("Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.write("Marks: " + marks + "\n")
file.close()
print("Student details saved.")
