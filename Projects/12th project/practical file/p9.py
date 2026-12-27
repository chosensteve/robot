#Write a program to read a text file report.txt word by word, find the longest word

file = input("Filename: ")


f = open(file, 'r')
word = f.read().split()
f.close()

print(word)

l = ''
for i in word:
    print(i)
    if len(i) > len(l):
        l = i

print('\nLongest Word:', l)
