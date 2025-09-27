# Copilot Instructions for Number Guessing Game

## Project Overview
- This is a beginner-friendly Python CLI game where the computer picks a random number and the user tries to guess it.
- The main logic is in `guessing_game.py`.
- The game flow: welcome message → random number selection → user guesses in a loop → feedback (too high/low/correct) → end message.

## Key Patterns & Conventions
- Use `random.randint(a, b)` for number selection.
- User input is handled with `input()` and compared to the secret number.
- Feedback is printed after each guess; the loop continues until the correct guess.
- Track the number of attempts for user feedback.
- All logic is currently in a single script; no external modules or packages required.

## Example Workflow
- Run the game: `python guessing_game.py` from the terminal in the project directory.
- The script prints instructions and prompts for user input.
- The game ends when the user guesses correctly, displaying the number of attempts.

## Extending the Game
- Optional features (see README):
  - Difficulty modes (change range)
  - Limited attempts
  - Play again option
- If adding features, keep user interaction clear and logic simple.

## File Reference
- `guessing_game.py`: Main game logic and entry point.
- `README.md`: Project description, rules, and feature ideas.

## Project-Specific Guidance
- Keep code readable and beginner-friendly.
- Use clear variable names (e.g., `random_num`, `guess`, `attempts`).
- Print user instructions and feedback for every input.
- No build or test scripts; run directly with Python.

---
For more details, see `README.md`.
