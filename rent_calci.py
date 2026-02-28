#rent calculator
rent =  int(input("Enter the rent amount: "))
food = int(input("Enter the food expenses: "))
electricity_spend = int(input("Enter the electricity expenses: "))
charge_per_unit = int(input("Enter the charge per unit: "))
persons = int(input("Enter the number of persons: "))
total_bill = electricity_spend * charge_per_unit

total_expense = rent + food + total_bill
per_person_expense = total_expense / persons
print("Total expense is: ", total_expense)
print("Per person expense is: ", per_person_expense)