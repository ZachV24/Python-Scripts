import random
from art import logo
print(logo)
print("Welcome to the number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

RANDOM_NUMBER = random.randint(1, 100)
amount_of_attempts = 0
continue_playing = True
print(RANDOM_NUMBER)
def choose_difficulty():
    easy_or_hard = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if easy_or_hard == "easy":
        attempts = 10
    elif easy_or_hard == "hard":
        attempts = 5
    return easy_or_hard, attempts

def easy_difficulty(attempts):
    print(f"You have {attempts} attempts left")

def hard_difficulty(attempts):
    print(f"You have {attempts} attempts left")

def play_game(attempts):
    while continue_playing:
        print(f"You have {attempts} attempts left")
        guess = int(input("Make a guess: "))
        if guess != RANDOM_NUMBER:
            attempts -= 1
        if attempts == 0:
            print("You ran out of guesses. You lose")
            print("Refresh the page to play again!")
            return
        if guess > RANDOM_NUMBER:
            print("Your guess is too high.")
        elif guess < RANDOM_NUMBER:
            print("Your guess is too low.")
        elif guess == RANDOM_NUMBER:
            print("Congratulations! You guessed the number!")
            print("Refresh the page to play again!")
            return


choice, amount_of_attempts = choose_difficulty()

if choice == "easy":
    play_game(amount_of_attempts)
elif choice == "hard":
    play_game(amount_of_attempts)