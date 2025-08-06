#This is a program that performs arithmetic and string fuctions. 

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
        
# Enter the desired operation to be done
operation = input("Enter operation (+, -, *, /): ")
# Perform calculations and display results
print(f"\nResults:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")