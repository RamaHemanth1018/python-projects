import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# password = ""
# for letter in range(1, nr_letters +1):
#     character = random.choice(letters)
#     password += character
# for number in range(1, nr_numbers +1):
#     r_numbers = random.choice(numbers)
#     password += r_numbers
# for number in range(1, nr_symbols +1):
#     r_symbols = random.choice(symbols)
#     password += r_symbols
#     print(password)

#hard version of password generator
password = []
# for letter in range(nr_letters):
#  password.append(random.choice(letters))
# for letter in range(nr_numbers):
#  password.append(random.choice(numbers))
# for letter in (nr_symbols):
#  password.append(random.choice(symbols))
#  random.shuffle(password)
#  print(f"your final password is: " + ''.join(password))

for letter in range(nr_letters):
 password += random.choice(letters)
for number in range(nr_numbers):
 password += random.choice(numbers)
for letter in range(nr_symbols):
 password += random.choice(symbols)
 random.shuffle(password)
 print(f"your final password is: " + ''.join(password))