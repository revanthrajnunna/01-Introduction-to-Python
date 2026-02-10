def is_palindrome(s):
    s = s.replace(" ","").lower()
    return s == s[::-1]

input = input("Enter the number or string: ")
if is_palindrome(input):
    print(f"The entered {input} is a palindrome")
else:
    print(f"The entered {input} is not a palindrome")
    