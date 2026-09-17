first_number = float(input("Enter first number: "))
operator = input("Enter operator: ")
second_number = float(input("Enter the second number: "))
operator = input("Enter operator: ")
third_number = float(input("Enter the third number: "))
if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    if second_number == 0:
        print("Cannot divide by zero")
    else:
        result = first_number / second_number
elif operator == "%":
    if second_number == 0:
        print("Cannot divide by zero")
    else:
        result = first_number % second_number
elif operator == "**":
    result = first_number ** second_number
else:
    print("Invalid operator")
print(f"Result: {result}")



