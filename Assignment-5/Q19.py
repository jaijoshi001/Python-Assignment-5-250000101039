# Assignment 5 - Question 19
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

num = int(input("Enter a number: "))
file = open("table.txt", "w")
for i in range(1, 11):
    file.write(str(num) + " x " + str(i) + " = " + str(num * i) + "\n")
file.close()
print("Table saved in table.txt")
