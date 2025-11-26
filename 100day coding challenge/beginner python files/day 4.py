# randomization - random number generator
# import random
#
# random_number = random.randint(0, 1)
# if random_number == 0:
#     print("Head")
# else:
#     print("tail")
import random

# lists
# cities = ["hyderabad", "warangal", "nalgonda", "secundrabad" ]
# cities[2] = "gachibowli"
# cities[3] = "hi-tech city"
# print(cities)

# who pays the bill generator variation 1
# friends =["praneeth", "abhinav", "putta", "hemanth"]
# # random = random.randint(0, 3)
# # if random == 0:
# #  print(friends[0])
# # elif random == 1:
# #     print(friends[1])
# # elif random == 2:
# #     print(friends[2])
# # else:
# #     print(friends[3])
#
# # who pays the bill generator variation 2
# random_friends = random.choice(friends)
# print(random_friends)
#
# # who pays the bill generator variation 3
# random = random.randint(0, 3)
# print(friends[random])

# nested lists
# fruits=["apple", "banana", "orange", "grapes", "mango"]
# vegiees =["carrot", "letusse", "cherry tomato","kelp"]
# dressings = ["mayonese", "musterd sause", "tomato ketchup", "cheese"]
#
# salad =[fruits, vegiees, dressings]
# print(salad[2][2])

# rock paper sissors game creation
user = int(input("what would you like to choose? 0 Rock, 1 paper, 2 sissors: "))
print(f"you choose {user}")
if user < 0 or user > 2:
    print("you choose wrong number, try again")

computer_choise = random.randint(0,2)
print(f"computer choose {computer_choise}")



if user == computer_choise:
    print("its draw")
elif user == 0 and computer_choise==2:
    print("you win")
elif user==1 and computer_choise ==0:
    print("you win")
elif user ==2 and computer_choise ==1:
    print("you win")
else:
    print("You lose!")









