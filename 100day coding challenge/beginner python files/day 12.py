# prime number finder
# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
#     return True
#
# is_prime(73)
import random

#  number guessing game

print("welcome to number guessing game!")
print("I'm thinking of a number between 1 and 100")

r_number = random.randint(1, 100)


def hard_mode():
    lives = 5
    while lives > 0:
        print(f"You have {lives} chances to guess the number")
        make_a_guess = int(input("Make a guess: "))
        if make_a_guess == r_number:
            print(f"you got it! the answer was {r_number}")
            break
        else:
            lives -= 1
            if make_a_guess > r_number:
                print("Too high")
            else:
                print("Too low")
    if lives == 0:
        print(f"Game over! The answer was {r_number}")


def easy_mode():
    lives = 10
    while lives > 0:
        print(f"You have {lives} chances to guess the number")
        make_a_guess = int(input("Make a guess: "))
        if make_a_guess == r_number:
            print(f"you got it! the answer was {r_number}")
            break
        else:
            lives -= 1
            if make_a_guess > r_number:
                print("Too high")
            else:
                print("Too low")
    if lives == 0:
        print(f"Game over! The answer was {r_number}")

difficulty = input("choose a difficulty: 'easy' or 'hard'\n").lower()
if difficulty == "":
    print("Oops you forgot to select the difficulty, please select diffculity level to play")
    difficulty = input("choose a difficulty: 'easy' or 'hard'\n").lower()

if difficulty == "hard":
    hard_mode()
else:
    easy_mode()








