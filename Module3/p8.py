# 8) Simple employee attendance and salary calculation system.

employees = {}

def add_employee():
    name = input("Employee name: ").strip()
    daily_rate = float(input("Daily salary rate: "))
    entry = employees.setdefault(name, {"days_present": 0, "daily_rate": 0.0})
    entry["daily_rate"] = daily_rate


def mark_present():
    name = input("Employee name: ").strip()
    if name not in employees:
        print("Employee not found.")
        return
    days = int(input("Days present to add: "))
    if days < 0:
        print("Days cannot be negative.")
        return
    employees[name]["days_present"] += days


def update_rate():
    name = input("Employee name: ").strip()
    if name not in employees:
        print("Employee not found.")
        return
    employees[name]["daily_rate"] = float(input("New daily salary rate: "))


def calculate_salary():
    name = input("Employee name: ").strip()
    if name not in employees:
        print("Employee not found.")
        return
    emp = employees[name]
    salary = emp["days_present"] * emp["daily_rate"]
    print(f"{name}: {emp['days_present']} days x {emp['daily_rate']:.2f} = {salary:.2f}")


def show_employees():
    print("\nCurrent Payroll Records:")
    for name, info in employees.items():
        salary = info["days_present"] * info["daily_rate"]
        print(
            f"- {name}: days_present={info['days_present']}, "
            f"daily_rate={info['daily_rate']:.2f}, salary={salary:.2f}"
        )
    print()


while True:
    print("Add employee: 'add'")
    print("Mark attendance: 'attend'")
    print("Update daily rate: 'rate'")
    print("Calculate one salary: 'salary'")
    print("Exit: 'exit'")

    user_input = input("Choose your option: ").strip().lower()

    if user_input == "add":
        add_employee()
    elif user_input == "attend":
        mark_present()
    elif user_input == "rate":
        update_rate()
    elif user_input == "salary":
        calculate_salary()
    elif user_input == "exit":
        break
    else:
        print("Invalid option.")
        continue

    show_employees()