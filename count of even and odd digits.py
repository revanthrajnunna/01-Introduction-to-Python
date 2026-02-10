def count_even_or_odd_digits(number):
    even_count = 0
    odd_count = 0

    while number > 0:
        digit = number % 10

        if digit % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

        number //= 10
    return even_count, odd_count

num = int(input("Enter the number: "))
even_count, odd_count =count_even_or_odd_digits(num)
print("The number of even digits are:",even_count)
print("The number of odd digits are:",odd_count)