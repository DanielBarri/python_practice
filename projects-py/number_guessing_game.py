import random
def number_guessing_game():
    secret_number = random.randint(1,100)
    user_guess = 0
    guesses_taken = 0
    guess_limit = 6
    while True:
        user_guess = int(input("Guess a number between 1 and 100: "))
        if user_guess == secret_number:
            print("Congratulations! You guessed the correct number after", guesses_taken + 1, "guesses.")
            break
        elif user_guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
        guesses_taken += 1
        if guesses_taken == guess_limit:
            print(f"Sorry, you've used all your guesses. The correct number was {secret_number}.")
            break

number_guessing_game()   