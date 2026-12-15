import random
import Game_Data


Celebrity_Dict = Game_Data.data
keep_playing = True

def comparison_1():
    entry = random.choice(Celebrity_Dict)
    name = entry["name"]
    follower_count = entry["follower_count"]
    description = entry["description"]
    country = entry["country"]
    print(f"Compare A: {name}, {follower_count}, {description}, from {country}")
    return name, follower_count, description, country

def comparison_2():
    entry = random.choice(Celebrity_Dict)
    name2 = entry["name"]
    follower_count2 = entry["follower_count"]
    description2 = entry["description"]
    country2 = entry["country"]
    print(f"Against B: {name2}, {follower_count2}, {description2}, from {country2}")
    return name2, follower_count2, description2, country2


def play_game():
    while keep_playing:
        score = 0
        _, follower_count, _, _ = comparison_1()
        _, follower_count2, _, _ = comparison_2()
        user_guess = str(input("Who has more followers? Type 'A' or 'B': ")).upper()
        if user_guess == "A":
            if follower_count > follower_count2:
                score += 1
                print(f"You're right! Current score: {score}")
            elif follower_count < follower_count2:
                print(f"You're wrong, Game over! Final score: {score}")
                break
        if user_guess == "B":
            if follower_count < follower_count2:
                score += 1
                print(f"You're right! Current score: {score}")
            elif follower_count > follower_count2:
                print(f"You're wrong, Game over! Final score: {score}")
                break

play_game()