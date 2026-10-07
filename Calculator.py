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



# # balance = 10000
# # withdrawal = 3000
# # balance = balance - withdrawal
# # print(balance)

# LOAD_NAME = "balance"
# LOAD_NAME = "withdrawal"
# BINARY_OP = "subtract"
# STORE_NAME = "balance"
# LOAD_NAME = print
# LOAD_NAME = "balance"
# CALL = 1
