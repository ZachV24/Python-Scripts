rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_images = [rock, paper, scissors]
import random
user_choice = int(input("What do you choose? Type 0 for rock, 1 for Paper, or 2 for Scissors: "))
if user_choice >= 0 and user_choice <= 3:
    print(game_images[user_choice])

opponent_choice = random.randint(0, 2)
print(game_images[opponent_choice])

if user_choice >= 3 or user_choice < 0:
    print("Invalid option!")
elif user_choice == 0 and opponent_choice == 2:
    print("You Win!")
elif opponent_choice == 0 and user_choice == 2:
    print("You Lose!")
elif opponent_choice > user_choice:
    print("You Lose!")
elif user_choice > opponent_choice:
    print("You Win!")
elif user_choice == opponent_choice:
    print("It's a tie!")