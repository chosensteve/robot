#Write a menu-driven program to create a tuple of integers, find the maximum element, count the occurrences of an integer, display all elements.

T = ()

def Create():
    global T
    l = []
    n = int(input("number of integers: "))
    for i in range(n):
        l.append(int(input("integer: ")))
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
        print("3.Find Maximum Element")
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