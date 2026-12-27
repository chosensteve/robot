#Write a menu driven program to create a dictionary, display dictionary, search a key

D = {}

def Add():
    global D
    n = int(input('Number of Items: '))
    for i in range(n):
        key = input('Key: ')
        value = int(input('Value: '))
        D[key] = value

def Display(): 
    print(D)

def Search():
    key = input('Key: ')
    print(D[key])

def menu():
    while True:
        print("0.Exit")
        print("1.Add Item")
        print("2.Display Items")
        print("3.Search Key")
    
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