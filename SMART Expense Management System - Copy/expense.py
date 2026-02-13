expenses = [25000]

n = int(input("How many expenses you want to enter: "))

for i in range(n):
    amount = float(input("Enter expense amount: "))
    expenses.append(amount)

total = sum(expenses)
average = total / len(expenses)

print("Total Expense:", total)
print("Average Expense:", average)

if total > 10000:
    print("Warning: You are spending too much!")
else:
    print("Good! Your expenses are under control.")