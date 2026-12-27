#Write a program to copy all the lines that start with vowels from one text file into another file.

#file = input("Filename: ")

f = open(r'C:\Users\Dev\Desktop\cs\Projects\12th project\practical file\doc.txt', 'r')
data = f.readlines()
f.close()

f = open(r'C:\Users\Dev\Desktop\cs\Projects\12th project\practical file\new.txt', 'w')
for i in data:
    line = i.lower().rstrip()
    if line[0] in ['a','e','i','o','u']:
        print(i)
        f.write(i)

f.close()

