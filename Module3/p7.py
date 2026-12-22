# 7) An employee wants to track daily expenses and control spending.
expenses = {
    "balance":0
}
expenses["balance"] = float(input("Input your current Balance: "));
while True:
    print(f"\nCurrent Balance: {expenses['balance']}\n")
    print(expenses)
    date = input("Enter date to add expenses (DD-MM-YYYY): ")
    if date == "exit":
        break

    category = input("Title: ")
    cost = float(input("Amount: "))

    expenses["balance"] -= cost

    expenses.setdefault(date, {})
    expenses[date]["category"] = category
    expenses[date]["cost"] = cost