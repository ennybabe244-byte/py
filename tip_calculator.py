while True:
    try:
        bill = float(input("Enter the total amount of the bill: "))
        if bill == 0:
            print("Invalid amount")
            break

        if bill < 0:
            print("total amount cannot be negative. \n")
            continue

        tip_percentage = float(input("Enter the amount you want to tip: "))
        if tip_percentage < 0:
            print("total amount cannot be negative. \n")
            continue

        people = int(input("Enter the number of people splitting the bill: "))
        if people < 0:
            print("number of people must be greater than 0. \n ")
            continue
    except ValueError:
        print(f"Invalid input! Please enter numbers only, not letters or words.\n")
        continue        


    tip_amount = bill * (tip_percentage / 100)    
    total_bill = bill + tip_amount
    amount_per_person = total_bill / people


    print(f"tip_amount:{tip_amount:.2f}")
    print(f"total_bill:{total_bill:.2f}")
    print(f"amount_per_person:{amount_per_person:.2f}")
    
    choice = input("Do you want to calculate another bill! (yes/no): ").lower().strip()


    if choice == "no" or choice == "n":
        print ("Good bye")
        break
