#Write a program to copy all the lines that start with vowels from one text file into another file.

file = input("Filename: ")

f = open(file, 'r')
data = f.readlines()
f.close()

f = open('new.txt', 'w')

print("lines copied: ")
for i in data:
    line = i.lower().rstrip()
    if line[0] in ['a','e','i','o','u']:
        print(i, end='')
        f.write(i)

f.close()

