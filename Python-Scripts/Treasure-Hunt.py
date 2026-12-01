print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
start_of_game = input("\n Would you like to go left or right?")
if start_of_game == "right":
    print("You fell into a hole. Game Over!")
elif start_of_game == "left":
    move_2 = input("You approached a river, would you like to swim across or wait for a boat?")
    if move_2 == "swim":
        print("A shark attacked you on your swim across. Game Over!")
    elif move_2 == "wait":
        move_3 = input("You found a boat! there are 3 different doors for you to choose from on the boat to stay in. Would you like to stay in the red, blue, or yellow door?")
        if move_3 == "blue":
            print("This door was crawling with beasts. Game Over!")
        elif move_3 == "red":
            print("This room spread a fire across the boat. Game Over!")
        elif move_3 == "yellow":
            print("You found the treasure! Congratulations! You Win!")
        else:
            print("This is an invalid answer. Game Over!")