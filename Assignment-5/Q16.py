# Assignment 5 - Question 16
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# Write mode replaces old content, while append mode adds new content.
file = open("mode_demo.txt", "w")
file.write("This is write mode.")
file.close()

file = open("mode_demo.txt", "a")
file.write("\nThis is append mode.")
file.close()

file = open("mode_demo.txt", "r")
print(file.read())
file.close()
