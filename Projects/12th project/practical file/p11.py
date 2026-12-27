#Write a program to create, search record of students
from pickle import load, dump
f = open('rec.dat', 'wb')
f.close()

def create():
    n = int(input("number of records: "))
    f = open('rec.dat', 'ab')
    for i in range(n):
        name = input('name: ')
        marks = int(input('marks: '))
        dump([name, marks], f)
    f.close()

def search():
    n = input("name: ")
    f = open('rec.dat', 'rb')
    try:
        while True:
            x = load(f)
            if x[0].lower() == n:
                print(x[1])
    except:
        pass
    f.close()


def menu():
    while True:
        print("0.Exit")
        print("1.Create Record")
        print("2.Search Record")

        c = int(input("Option: "))
        print()
        if c == 0:
            break
        elif c==1:
            create()
        elif c==2:
            search()
        else:
            print("invalid option")
        print()

menu()