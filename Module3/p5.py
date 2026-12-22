# 5) Check password length, uppercase, lowercase, digits, and special characters.
import re

pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

while True:
    print("type q to quit")
    user_input = input("Enter your password: ")
    if user_input == "q":
        break
    is_valid = bool(re.match(pattern, user_input))

    if is_valid:
        print("password matched the critaria")
    else:
        print("password should be minumum 8 chracter long \nand must contain uppercase, lowercase, digits, and special characters")  