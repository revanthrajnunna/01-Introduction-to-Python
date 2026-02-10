# Reverse a String

def string_reverse(str):
    str = str[::-1]
    return str

string = input("Enter the Number: ")
print(string_reverse(string))

# Reverse a Number

def number_reverse(num): 
    reverse_number = 0
    while num > 0:
        remainder = num % 10
        reverse_number = (reverse_number * 10) + remainder
        num //= 10
    return reverse_number
number = int(input("Enter the number: "))
print(number_reverse(number))

