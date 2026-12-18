import random

def play_guessing_game():
    """Run a number guessing game with five attempts."""

    secret_number = random.randint(1, 20)
    max_attempts = 5

    print("Assistant: I'm thinking of a number between 1 and 20.")
    print(f"Assistant: You have {max_attempts} attempts to guess it.")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{max_attempts} - Enter your guess: "))

            if guess < 1 or guess > 20:
                print("Assistant: Please enter a number between 1 and 20.")

            elif guess == secret_number:
                print("Assistant: Correct! You guessed the number!")
                return

            elif guess < secret_number:
                print("Assistant: Try a higher number.")

            else:
                print("Assistant: Try a lower number.")

        except ValueError:
            print("Assistant: Please enter a valid whole number.")

    print(f"Assistant: Game over! The number was {secret_number}.")
