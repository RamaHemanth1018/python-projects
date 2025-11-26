import random
from enum import nonmember

def hand():
    user_hand = u_random_number[:]
    dealer_hand = u_random_number[1:]
    print(f"user hand is: {user_hand}, dealer hand is: {dealer_hand}")
    while True:
         another_card = input("Type 'y' to get another card, type 'n' to pass:")
         if another_card == "y":
            new_number = random.choice(user_numbers)
            user_hand.append(new_number)
            total = sum(user_hand)
            print(f"your new number is: {new_number}, your hand: {user_hand}, total is: {total}")
            if total > 21:
                print("Bust! you went over 21.")
                return
         elif another_card == "n":
            break
         else:
             print("wrong input please select 'Y', or 'N'\n")

    dealer_total = sum(dealer_hand)
    if dealer_total < 17:
        new_number = random.choice(user_numbers)
        dealer_hand.append(new_number)
        dealer_total = sum(dealer_hand)
        print(f"dealer hand is: {dealer_hand}, and total is: {dealer_total}")

    user_total = sum(user_hand)
    if user_total > 21:
        print("Bust! Dealer wins")
    elif dealer_total > 21 or user_total > dealer_total:
        print("you won")
    elif user_total == dealer_total:
        print("It's a TIE")
    else:
        print("DEALER WINS")


continous =True
while continous:
    user_numbers = [11, 1, 2, 3, 4, 5, 6, 7, 8 ,9, 10, 10, 10, 10]
    u_random_number = random.choices(user_numbers, k=2)
    hand()
    play_again = input("want to play again? type 'y' or 'n'\n").lower()
    if play_again != "y":
        print("="*30)
        print("Thanks For Playing, Do Play Again")
        print("="*30)
        continous = False