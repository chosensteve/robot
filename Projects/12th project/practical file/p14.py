#Write a Python program to imlpement stack operations (push and pop) in a list.

stack = []

def push():
    val = int(input("Enter value to push: "))
    stack.append(val)

def pop():
    if len(stack) == 0:
        print("Stack Underflow")
    else:
        val = stack.pop()
        print("Popped element:", val)

def display():
    if not stack:
        print("Stack is empty")
    else:
        for i in range(len(stack) - 1, -1, -1):
            print(stack[i])

def menu():
    while True:
        print("0.Exit")
        print("1.Push")
        print("2.Pop")
        print("3.Display")
        c = int(input("Enter choice: "))

        print()
        if c == 0:
            break
        elif c == 1:
            push()
        elif c == 2:
            pop()
        elif c == 3:
            display()
        else:
            print("Invalid choice")
        print()
        
menu()
