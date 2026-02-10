def character_type(char):
    if char.isalpha():
        if char.isupper():
            print("Entered character is Uppercase")
        else:
            print("Entered character is Lowercase")
    elif char.isdigit():
        print("Entered character is Digit")
    else:
        print("Entered character is Special Case")

char_input = input("Enter the character: ")
if len(char_input) == 1:
    character_type(char_input)
else:
    print("Invalid character. Please enter only a single character")

