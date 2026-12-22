# 3) Generate a random number and allow users to guess until they find the correct answer.

import random

while True:
    guess = random.randint(1,3)
    print("\nType 'q' to Quite")
    user_input = input("Guss the random number between 1 to 3:  ")

    if user_input == "q":
        break

    if int(user_input) == guess:
        print("Congratulations! your guess is correct")
    else: 
        print("Opps! Wrong number... Try Again")