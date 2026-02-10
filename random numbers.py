import random

def generate_random_numbers(count):
    random_numbers = []
    for _ in range(count):
        random_numbers.append(random.randint(1,100))
    return random_numbers

num_count = int(input("Enter the number of random number you want to generate: "))
rand_num = generate_random_numbers(num_count)
print("Random Numbers: ", rand_num)