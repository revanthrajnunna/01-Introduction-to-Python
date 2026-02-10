def multiplication_table(number, limit):
    print("Multiplication Table for", number , "is: ")
    for i in range(1, limit + 1):
        print(number, "*", i , "=", number*i)

num = int(input("Enter the number: "))
table_limit = int(input("Enter the multiplication table limit: "))
multiplication_table(num, table_limit)