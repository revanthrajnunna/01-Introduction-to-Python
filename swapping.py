#swapping without temp 

def swapping(a,b):
    print("Before Swapping: a =",a, "b=",b)
    
    a = a + b
    b = a - b
    a = a - b
    print("After swapping: a=", a, "b=", b)

swapping(4, 7)

# Swapping with temp

def swapping(a, b):
    print("Before sawpping a=",a, "b=",b)

    temp = a
    a = b
    b = temp

    print("After swapping: a=",a,"b=",b)
swapping(5,6)