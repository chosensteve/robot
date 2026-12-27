#Write a program to input two numbers and demonstrate the use of arithmetic, relational, logical operators on them.

x = int(input("First digit: "))
y = int(input("Second Digit: "))

print("\nArithmatic Operators")
print("x +  y  =", x+y)
print("x -  y  =", x-y)
print("x *  y  =", x*y)
print("x ** y  =", x**y)
try:
    print("x /  y  =", x/y)
    print("x // y  =", x//y)
    print("x %  y  =", x%y)
except ZeroDivisionError:
    print("can not perform division (/), floor divison (//) and modulo (%) opretation by 0")

print("\nLogical Operators")
print("x == y  =", x==y)
print("x != y  =", x!=y)
print("x >  y  =", x>y)
print("x <  y  =", x<y)

print("\nRelational Operators")
print("x > y  and  x > 0 =", x>y and y>0)
print("x < 0  or  y < 0  =", x<0 or y<0)
print("not (x <= y)      =", not(x<=y))