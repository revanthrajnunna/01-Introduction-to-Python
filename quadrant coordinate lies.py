def coordinates(x, y):
    if x>0 and y>0:
        print(f"The coordinates ({x},{y}) lies in first quadrant")
    elif x<0 and y>0:
        print(f"The coordinates ({x},{y}) lies in the second quadrant")
    elif x<0 and y<0:
        print(f"The coordinates ({x},{y}) lies in the third quadrant")
    elif x>0 and y<0:
        print(f"The coordinates ({x},{y}) lies in the fourth quadrant")
    elif x == 0 and y!=0:
        print(f"The coordinates ({x},{y}) lies on the xaxis")
    else:
        print(f"The coordinates ({x},{y}) lies on the y axis")

x = float(input("Enter the x coordinate: "))
y = float(input("Enter the y coordinate: "))
coordinates(x,y)