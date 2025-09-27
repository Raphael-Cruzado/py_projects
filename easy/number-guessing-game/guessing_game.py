import random

random_num = random.randint(1, 10)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10.")

guess = None
while guess != random_num:
    try:
        guess = int(input("Enter your guess: "))
        if guess < random_num:
            print("Too low! Try again.")
        elif guess > random_num:
            print("Too high! Try again.")
    except ValueError:
        print('Invalid input. Please enter a number.')

print(f"🎉 Correct! You guessed it. The number was: {random_num}")