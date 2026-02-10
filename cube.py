def cube_of_number(start, end):
    for i in range(start, end + 1):
        if i > 0:
            print(i**3)
    
start_range = int(input("Enter the starting range: "))
end_range = int(input("Enter the end range: "))
cube_of_number(start_range, end_range)