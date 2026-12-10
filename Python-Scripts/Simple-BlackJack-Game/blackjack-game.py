import random
import art
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def play():
    to_start = input("Want to play a game of blackjack? type 'y' or 'n'.")

    want_to_play = True

    while want_to_play:
        print("\n" * 20)
        print(art.logo)
        if to_start == 'n':
            want_to_play = False
            break

        players_cards = [random.choice(cards), random.choice(cards)]
        dealers_cards = [random.choice(cards), random.choice(cards)]
        round_active = True
        while round_active:
            player_score = sum(players_cards)
            dealers_score = sum(dealers_cards)
            print(f"your cards: {players_cards}, current score: {player_score}")
            print(f"dealer's first card: {dealers_cards[0]}")
            if player_score > 21 and 11 in players_cards:
                players_cards.remove(11)
                players_cards.append(1)
                player_score = sum(players_cards)

            if player_score > 21:
                round_active = False
            else:
                draw_again = input("Would you like another card? type 'y' or 'n'.")
                if draw_again == 'y':
                    players_cards.append(random.choice(cards))
                else:
                    round_active = False

            while dealers_score < 17:
                dealers_cards.append(random.choice(cards))
                dealers_score = sum(dealers_cards)
                if dealers_score > 21 and 11 in dealers_cards:
                    dealers_cards.remove(11)
                    dealers_cards.append(1)
                    dealers_score = sum(dealers_cards)

            if round_active == False:
                print("Game over")
                if player_score > dealers_score and player_score < 21:
                    print(f"your score: {player_score}, dealer score: {dealers_score} You Win!")
                elif player_score > 21:
                    print(f"your score: {player_score}, dealer score: {dealers_score} You Lost! You broke 21")
                elif player_score == 21:
                    print(f"your score: {player_score}, dealer score: {dealers_score} You won double! You hit 21")
                elif player_score == dealers_score:
                    print(f"your score: {player_score}, dealer score: {dealers_score} You draw.")
                elif player_score < dealers_score:
                    print(f"your score: {player_score}, dealer score: {dealers_score} You Lost!")
            to_start = input("Want to play a game of blackjack? type 'y' or 'n'.")

play()