import random
import hangman_words
import hangman_art

word_list = hangman_words.word_list
lives = 6
stages = hangman_art.stages

logo = hangman_art.logo
print(logo)
chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)

game_over = False
correct_letters = []
letters_guessed = []
while not game_over:

    print(f"****************************<???>{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()

    display = ""
    if guess in letters_guessed:
        print(f"you've already guessed that letter: {guess}")
        continue
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print("Word to guess: " + display)
    letters_guessed += [guess]
    print(f"the letters you've guessed are: {letters_guessed}")

    if guess not in chosen_word:
        print(f"you guessed that letter: {guess}, that's not in the word. You lose a life!")
        lives -= 1

        if lives == 0:
            game_over = True

            print(f"***********************IT WAS {chosen_word} YOU LOSE**********************")

    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")

    print(stages[lives])
