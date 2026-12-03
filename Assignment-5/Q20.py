# Assignment 5 - Question 20
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("numbers.txt", "w")
for i in range(1, 101):
    file.write(str(i) + "\n")
file.close()
print("First 100 natural numbers saved.")
