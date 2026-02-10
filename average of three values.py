# Using Defined Function

def average(a, b, c):
    print("Average of the given three numbers: ", (a+b+c)/3)

average(3, 5, 7)

# By taking input from the user

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

average = (num1 + num2 + num3)/3

print("The average of the given number is: ", average)