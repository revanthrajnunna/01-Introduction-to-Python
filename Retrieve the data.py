sentence = (input("Enter the sentence: "))
print(sentence)
words = sentence.split()
print("Words in the given sentence: ", words)
for word in words:
    print("Letters in {} word:" .format(word))
    for letters in word:
         print("Letter:", letters)