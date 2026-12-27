x = 20        #Global Variable
print("globally x =",x)

def show():
	x=10
	print("Inside show(): x = ", x)
def change():
	global x
	x=x+20

show()
print("global x is still =",x)
change()
print("after change x =", x)
