#Write a program to implement a stack using a dictionary of receipts with push() to add a customer's bill and pop() to remove and display it.

stack = []

def push():
    c_name = input("Customer name: ")
    item = input("Item: ")
    cost = input("Amount Paid: ")
    receipt = {"Customer Name":c_name, "Item Name":item, "Amount Paid":cost}
    stack.append(receipt)

def pop():
    if len(stack) == 0:
        print("Stack Underflow")
    else:
        receipt = stack.pop()
        print("Popped element:", receipt)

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
        elif c==3:
            display()
        else:
            print("Invalid choice")
        print()
menu()
