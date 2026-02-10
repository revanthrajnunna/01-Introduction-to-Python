def prime_number(start, end):
    for i in range(start, end + 1):
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    break
            else: 
                print(i)
        
start_range = int(input("Enter the start range: "))
end_range = int(input("Enter the end range: "))
prime_number(start_range, end_range)