#Write a program to update the student's marks.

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

def update():
    rec = []
    n = input("name: ").lower()
    new_marks = int(input("new marks: "))
    f = open('rec.dat', 'rb')
    try:
        while True:
            x = load(f)
            if x[0].lower() == n:
                x[1] = new_marks
            rec.append(x)
    except EOFError:
        pass
    finally:
        f.close()
    
    f = open('rec.dat', 'wb')
    for i in rec:
        dump(i,f)
    f.close()

def display():
    f = open('rec.dat', 'rb')
    try:
        while True:
            print(load(f))
    except EOFError:
        pass

def menu():
    while True:
        print("0.Exit")
        print("1.Create Record")
        print("2.Update Record")
        print("3.Display Records")

        c = int(input("Option: "))
        print()
        if c == 0:
            break
        elif c==1:
            create()
        elif c==2:
            update()
        elif c==3:
            display()
        else:
            print("invalid option")
        print()

menu()