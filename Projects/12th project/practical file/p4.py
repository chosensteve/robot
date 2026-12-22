#Write a menu-driven program in Python to perform basic operations on a tuple, allowing the user to find the maximum element, count the occurrences of a specified item, display all elements, and exit the program.

T = ()

def Create():
    global T
    l = []
    while True:
        n = input("Number to add ('q' to quit): ").lower()
        if n == 'q':
            break
        else:
            l.append(int(n))
    T = tuple(l)

def Display():
    print(T)

def Max_El():
    print('Maximum Element is:', max(T))

def Count_El():
    i = int(input('Element: '))
    c = T.count(i)
    if c == 0:
        print("integer not in tuple")
    else:
        print("count: ", c)

def menu():
    while True:
        print("0.Exit")
        print("1.Create Tuple")
        print("2.Display Elements")
        print("3.Find Maximum Elelment")
        print("4.Count Element")
    
        c = int(input("Option: "))
        print()

        if c == 0:
            break
        elif c == 1:
            Create()
        elif c == 2:
            Display()
        elif c == 3:
            Max_El()
        elif c == 4:
            Count_El()
        else:
            print("invalid option")
        print()

menu()