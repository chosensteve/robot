#Write a program to read a text file line by line and display each line on the screen.

file = input("filename: ")

f = open('doc.txt', 'r')
line = f.readline()
while line:
    print(line, end='')
    line = f.readline()
f.close()

