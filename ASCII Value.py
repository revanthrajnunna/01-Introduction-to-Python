def ascii_value(char):
    return ord(char)

character_input = (input("Enter a character: "))
character = ascii_value(character_input)
print("The ASCII Value of the given character is: ", character)