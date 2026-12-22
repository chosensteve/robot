#Write a Python program to create a dictionary whose keys are student names and whose values are their total marks out of 100. Perform the following operations using the dictionary:
#(a) Ask the user to enter a student's name and display their marks (or an appropriate message if not found).
#(b) Print all the student names in alphabetical order.
#(c) Update the marks of an existing student (or add them as a new entry if not found).
#(d) Print all the (key-value) pairs sorted by marks in ascending order.

D = {}

def Add():
    global D
    name = input('Name: ')
    marks = int(input('Marks: '))
    D[name] = marks

def Display():
    print(D)

def menu():
    while True:
        print("0.Exit")
        print("1.Add Student")
        print("2.Display List of student and marks")
        print("3.Search Student Marks")
        print("4.Update Student Marks")
    
        c = int(input("Option: "))
        print()

        if c == 0:
            break
        elif c == 1:
            Add()
        elif c == 2:
            Display()
        elif c == 3:
            Search()
        else:
            print("invalid option")
        print()

menu()