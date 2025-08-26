import random

while True:
    roll = input("Role dice? (y/n): ").lower()
    number_of_attempts = 0
    if roll == 'y':
        dice_number = int(input("How many dice do you want to roll?: "))
        number_of_attempts += dice_number
        for x in range(dice_number):
            dice1 = random.randint(1, 6)
            print(f"You rolled a {dice1}")
        print(f"Total rolls so far: {number_of_attempts}")
    elif roll == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
