def fibonacci_series(num):
    a, b = 0, 1
    sequence = []
    for i in range(num):
        sequence.append(a)
        a , b = b , a + b
    return sequence

number = int(input("Enter the number: "))
print(fibonacci_series(number))