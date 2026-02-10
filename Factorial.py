# In a defined function

def factorial(n):
    if(n == 0):
        return 1
    else:
        return n*factorial(n-1)
    
num = int(input("Enter the number: "))
print("The factorial of ",num, "is: ", factorial(num))

# Without a defined function

num1 = int(input("Enter the number: "))
if num1 == 0:
    print("1")
else:
    print("The Factoriial of the number is: ", num*factorial(num-1))
