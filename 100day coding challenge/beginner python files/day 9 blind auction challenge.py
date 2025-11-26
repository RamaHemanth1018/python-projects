def find_highest_bidder(auction_bids):
    winner = ""
    highest_bid = 0
    for bidder in auction_bids:
        bid_amount = auction_bids[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner of the secret auction is {winner} and their bid is ${highest_bid}.")

print("Welcome to the secret auction program!")

auction_bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name? ")
    bid_amount = int(input("What is your bid amount? $"))
    auction_bids[name] = bid_amount
    additional_bid = input("Are there any other bidders? Type 'Yes' or 'No': ").lower()
    if additional_bid == "yes":
        print("\n"*50)
    elif additional_bid == "no":
        continue_bidding = False
        find_highest_bidder(auction_bids)



