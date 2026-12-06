print("Welcome to the Bidding Program")
continue_playing = True
bid_dictionary = {}
def bidding():
    user_input = input("Please enter your name: ")
    bid_amount = int(input("Please enter your bid: "))
    bid_dictionary[user_input] = bid_amount

while continue_playing:
    bidding()
    keep_playing = input("Would you like to bet more? (yes/no): ").lower()
    if keep_playing == "no":
        continue_playing = False
    else:
        print("\n" * 20)

def find_highest_bid(bidding_record):
    highest_bid = 0
    winner = ""

    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"congratulations! {winner} is your highest bidder!")

find_highest_bid(bid_dictionary)