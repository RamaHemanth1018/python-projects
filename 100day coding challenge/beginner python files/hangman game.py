import random

print('''Welcome to hangman game.
Rules:
Guess a letter to complete the word before the hangman is hanged''')

words =["hemanth", "ameer", "payal","mounika", "preethi","photo", "mobile", "along", "talk", "chocolate", "walking"]
chosen_word = random.choice(words)
print (chosen_word)


placeholder =["-"] * len(chosen_word)


guessed_letters =[]
lives =5
game_over = False
while not game_over:
    guess = input("Guess a letter: ").lower()
# this is way is bit advanced where we are connecting the placeholder by coverting it to list and running it
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue
    else:
        guessed_letters.append(guess)


    if guess in chosen_word:
        for index, letter in enumerate(chosen_word):
            if letter == guess:
                placeholder[index] = guess

    else:
        lives -= 1
        print(f"You lost a life remaining lives is:{lives}")

    print("".join(placeholder))

    if "-" not in placeholder:
        game_over = True
        print("you won")
    elif lives ==0:
        game_over = True
        print("You lost")

# this is the basic way where placeholder is just for the user view
# to see the ---- as per the word length and then we create a new empty list assigning it the chosen word
# and see if the guess letter is in the word, in the new list we add the letter and for the remaing we add dash
# that means we are creating the dashes as the user the input
# display = ""
# for letter in chosen_word:
#     if letter == guess:
#         display += letter
#     else:
#         display = "-"
# print(display)





