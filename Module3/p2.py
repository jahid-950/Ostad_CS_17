#2)  Build a calculator that performs addition, subtraction, multiplication, and division.
result = float(input("Enter a number: "))

while True:
    operator = input("Enter operator (+, -, *, /) or '=' to finish: ").strip()

    if operator == "=":
        break

    num = float(input("Enter next number: "))

    if operator == "+":
        result += num
    elif operator == "-":
        result -= num
    elif operator == "*":
        result *= num
    elif operator == "/":
        if num == 0:
            print("Error: Cannot divide by zero.")
            continue
        result /= num
    else:
        print("Invalid operator. Please try again.")

print(f"Final Result: {result}")