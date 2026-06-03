total_numbers = int(input("Enter the total number of numbers: "))
print("The numbers are: ",total_numbers)

expenses = []
# Taking input from the user for each expense and adding it to the list of expenses 

for i in range(total_numbers):
    expense = int(input("Enter the expense: " + str(i) + ": "))
    expenses.append(expense)
total_expense = sum(expenses)
print("The total expense is: " + str(total_expense))

