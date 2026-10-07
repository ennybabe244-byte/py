# # For loop on a list
# numbers = [2, 4, 6, 8]
# product = 1
# for number in numbers:
#     product = product * number
# # print('The product is:', product)
# if age >= 18 and country == "Nigeria":
#     return "Eligible"
# else:
#     return "Not eligible"
def password_strength(password):
    pass
    if len(password.strip()) < 8:
        return "Weak"
    has_letters = False
    has_digits = False

    for char in password:
        if char.isalpha():
            has_letters = True
        elif char.isdigit():
            has_digits = True
    
    if has_letters and has_digits:
        return "Strong"
    else:
        return "Medium"
print(password_strength("programming11"))
