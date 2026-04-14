import random

def number_guessing_game(): # Function to implement the number guessing game.
    print("Welcome to the Number Guessing Game!")
    number_to_guess = random.randint(1, 100) # Random number between 1 and 100.
    attempts = 0

    while True:
        try: #Prompt the user for guessing a number.
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.") # correct guess.
                break
        except ValueError: # Handle non-integers inputs.
            print("Please enter a valid number.")

 # This line is not needed in python scripts, but it good pratice to include it.
if __name__ == "__main__":
    # Start the game
    number_guessing_game()