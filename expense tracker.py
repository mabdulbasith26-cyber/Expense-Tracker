expenses = []

while True:
    item = input("Enter expense name (or stop): ")
    if item.lower() == "stop":
        break
    amount = float(input("Enter amount: "))
    expenses.append((item, amount))

print("\n--- Expense Report ---")
total = 0

for item, amount in expenses:
    print(item, ":", amount)
    total += amount

print("Total Expenses:", total)
