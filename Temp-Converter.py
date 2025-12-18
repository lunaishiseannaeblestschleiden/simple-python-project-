# Temperature Converter Program
# This program converts temperature between Celsius and Fahrenheit

print("Temperature Converter")
print("1 - Celsius to Fahrenheit")
print("2 - Fahrenheit to Celsius")

# Ask the user to choose an option
choice = input("Enter your choice (1 or 2): ")

# Celsius to Fahrenheit
if choice == "1":
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit is:", fahrenheit)

# Fahrenheit to Celsius
elif choice == "2":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print("Temperature in Celsius is:", celsius)

# If the user enters an invalid choice
else:
    print("Invalid choice. Please run the program again.")