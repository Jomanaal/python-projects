budget = 1000

print("=== Business Expense Tracker ===")

expense = input("Enter expense name: ")
amount = float(input("Enter expense amount: "))

remaining_budget = budget - amount

print("Expense:", expense)
print("Amount:", amount, "€")
print("Remaining budget:", remaining_budget, "€")

if remaining_budget < 0:
    print("Budget exceeded!")
elif remaining_budget <= 100:
    print("Warning: Budget is almost used!")
else:
    print("Expense is within budget.")