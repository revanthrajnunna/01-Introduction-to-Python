# f-string

sentence = "Hi my name is {} and I am from {}"
name = "Revanth Raj N"
place = "Bangalore"

print(sentence.format(name, place))

print(f"Hi my name is {name} and I am from {place}")

# Docstring

def name(n):
    """This is a Docstring"""
    print(n)

nameee = "Revanth Raj N"
name(nameee)
print(name.__doc__)

#PEP 8 (Python Enhancement Proposal)
# It is the Zen of Python 
# It is an Easter Egg that is inserted in python
# We can access it by using "Import this" in the terminal

