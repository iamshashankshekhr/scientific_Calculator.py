import math
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a*b

def devide(a,b):
    return a/b

def power(a,b):
    return math.pow(a , b)


def square_root(a):
    return a**2


def logaritham(a):
    return math.log(math.radians(a))

def sine(a):
    return math.sin(math.radians(a))

def cose(a):
    return math.cos(math.radians(a))

def tanu(a):
    return math.tan(math.radians(a))


print("Press 0-9 Which Operation You Want to Perform")
print("1.add")
print("2.subtract")
print("3.multiply")
print("4.devide")
print("5.power")
print("6.square root")
print("7.logaritham")
print("8.sin")
print("9.cos")
print("10.tan")

a = int(input("Select 0-9 Which Operation You Want to Perform: "))

if a in [1,2,3,4,5]:
    num1 = float(input())
    num2 = float(input())
    if a == 1:
        print(add(num1,num2))
    elif a == 2:
        print(subtract(num1,num2))
    elif a == 3:
        print(multiply(num1,num2))
    elif a == 4:
        print(devide(num1,num2))
    elif a == 5:
        print(power(num1,num2))
else:
    num = float(input())
    if a == 6:
        print(square_root(num))

    elif a == 7:
        print(logaritham(num))

    elif a == 8:
        print(sine(num))
    

    elif a == 9:
        print(cose(num))
    

    elif a == 10:
        print(tanu(num))
