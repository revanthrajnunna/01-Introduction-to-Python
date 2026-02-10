def celius_to_farenheit(celsius):
    farenheit = (celsius * 9 / 5) + 32
    return farenheit

num = int(input("Enter the temperature in celsius: "))
converted = celius_to_farenheit(num)
print("The converted temperature is: ", converted)