🎯 Number Guessing Game

A fun beginner-friendly Python project where the computer picks a random number, and the user tries to guess it.
📝 How the App Works

    Start Game

        The program welcomes the user and explains the rules.

        Example:

    Welcome to the Number Guessing Game!
    I'm thinking of a number between 1 and 100.
    Can you guess what it is?

Computer Chooses a Number

    The app uses Python’s random.randint() to pick a secret number within the chosen range (e.g., 1–100).

User Inputs a Guess

    The program asks the user:

    Enter your guess: 

Check the Guess

    If the guess is too high, the program says:

Too high! Try again.

If the guess is too low, the program says:

Too low! Try again.

If the guess is correct, the program says:

        🎉 Correct! You guessed it in X attempts.

    Repeat Until Correct

        The program loops until the user guesses the correct number.

        Each wrong guess counts toward the total attempts.

    Game End

        Once the correct number is guessed, the program thanks the user for playing and ends.

💡 Optional Features

    Difficulty Modes: Easy (1–50), Medium (1–100), Hard (1–500)

    Limited Attempts: The player only gets a set number of tries.

    Play Again Option: Ask the user if they want to start a new game.