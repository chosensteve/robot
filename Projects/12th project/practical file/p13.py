#Write a program to append new employee records and search by employ ID.

import csv
f = open('emp.csv', 'w', newline='')
f.close()

def create():
    n = int(input("number of records: "))
    f = open('emp.csv', 'a', newline='')
    w = csv.writer(f)
    for i in range(n):
        print()
        e_id = int(input("Id: "))
        name = input('name: ')
        dept = input('Department: ')
        sal = int(input('Salary: '))
        w.writerow([e_id, name, dept, sal])
    f.close()

def search():
    n = input("ID: ")
    f = open('emp.csv', 'r', newline='')
    rec = csv.reader(f)
    check = 0
    for i in rec:
        if i[0]==n:
            print(i)
            check = 1
    if check==0:
        print('record not found')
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