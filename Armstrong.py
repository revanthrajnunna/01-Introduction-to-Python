def is_armstrong(number):
    digits = str(number)
    length = len(digits)

    armstrong = sum(int(digit) ** length for digit in digits)
    return armstrong == number

input = int(input("Enter the number:"))
if is_armstrong(input):
    print(f"{input} is a Armstrong Number")
else:
    print(f"{input} is not a Armstrong Number")