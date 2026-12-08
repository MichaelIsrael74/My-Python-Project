

import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

guess = 0

print("=====WELCOME TO MICHAEAL NUMBER GUESSING GAME!=======")
print("∆Guess a number between 1 and 10.∆")

# Keep asking until the player gets it right
while guess != secret_number:

    guess = int(input("Guess the number: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations Champ!")
        print("====YOU WON===")
