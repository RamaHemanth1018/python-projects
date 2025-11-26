# #rollarcoster ticket generator by using if/else
# print("welocme to rollercoster ride")
# height = int(input("what is your height in cm"))
#
# if height >= 120:
#     print("you can ride the rollercoster")
# else:
#     print("sorry you have be taller than 120cm to ride the rollercoster")

# modulo even operator
# number_to_check = int(input("what number would you like to check"))
# if number_to_check % 2 ==0:
#     print("even")
# else:
#     print("odd")

# nested if/else statements
# print("welocme to rollercoster ride")
# height = int(input("what is your height in cm"))
#
# if height >= 120:
#     print("you can ride the rollercoster")
#     age = int(input("what is your age? "))
#     if age <= 18:
#         print("please pay 7$ for the ticket")
#     else:
#         print("please pay 15$ for the ticket")
# else:
#     print("sorry you have be taller than 120cm to ride the rollercoster")

# nested elif statements
# print("welocme to rollercoster ride")
# height = int(input("what is your height in cm"))
#
# if height >= 120:
#     print("you can ride the rollercoster")
#     age = int(input("what is your age? "))
#     if age <= 12:
#         print("please pay 5$ for the ticket")
#     elif age <= 18:
#         print("please pay 7$ for the ticket")
#     else:
#         print("please pay 15$ for the ticket")
# else:
#     print("sorry you have be taller than 120cm to ride the rollercoster")

#multiple if statements
# print("welocme to rollercoster ride")
# height = int(input("what is your height in cm"))
# bill = 0
#
# if height >= 120:
#     print("you can ride the rollercoster")
#
#     age = int(input("what is your age? "))
#     if age <= 12:
#         bill = 5
#         print("child ticket 5$")
#     elif age <= 18:
#         bill =7
#         print("teen ticket")
#     else:
#         bill = 15
#         print("adult ticket")
#
#     photo = input("do you want to take a photo? Type Y for yes and N for no")
#
#     if photo == "Y":
#         bill +=3
#     print(f"your final bill is {bill}")
#
# else:
#     print("sorry you have be taller than 120cm to ride the rollercoster")



# pizza online booking system variation 1
# print("welcome to dominos online pizza delivery system ")
# size = input("what is the size of the pizza you want? Type S for small, M for medium and L for large ")

# bill =0
# if size == "s":
#     bill = 15
#     print("you have chosen small pizza")
# if size == "m":
#     bill = 20
#     print("you have chosen medium pizza")
# if size == "l":
#     bill = 25
#     print("you have chosen large pizza")
#
# pepperoni = input("do you want pepperoni on your pizza? Type Y or N ")
# if pepperoni == "Y":
#  bill = bill + 2
#  print("added pepperoni")
#
# extra_cheese = input("do you want extra cheeze on your pizza? Type Y or N ")
# if extra_cheese == "Y":
#  bill = bill + 1
#  print("added cheese")
#
# bill = bill
# print(f"total amount is {bill}")


# pizza online booking system variation 2
# print("welcome to dominos online pizza delivery system ")
# size = input("what is the size of the pizza you want? Type S for small, M for medium and L for large ")
# pepperoni = input("Would you like to have pepperoni on your pizza? Type Y or N ")
# cheese = input("would you like extra cheese? Type Y or N ")
# bill =0
#
# if size == "s":
#     bill = 15
#     print("you have chosen small pizza")
#     if pepperoni == "Y":
#         bill += 2
#         print("added pepperoni")
#         if cheese == "Y":
#             bill += 1
#             print("added cheese")
#
# if size == "m":
#     bill = 20
#     print("you have chosen small pizza")
#     if pepperoni == "Y":
#         bill += 3
#         print("added pepperoni")
#         if cheese == "Y":
#             bill += 1
#             print("added cheese")
#
#
# if size == "l":
#     bill = 25
#     print("you have chosen small pizza")
#     if pepperoni == "Y":
#         bill += 3
#         print("added pepperoni")
#         if cheese == "Y":
#             bill += 1
#             print("added cheese")
#
# bill = bill
# print(f"your total bill is {bill}")


# pizza online delivery system variation 3 using all if/elif/else
print("welcome to dominos online pizza delivery system ")
size = input("what is the size of the pizza you want? Type S for small, M for medium and L for large ")
pepperoni = input("Would you like to have pepperoni on your pizza? Type Y or N ")
cheese = input("would you like extra cheese? Type Y or N ")
bill =0

if size == "s":
    bill += 15
elif size =="m":
    bill += 20
elif size =="l":
    bill += 25
else:
    print("you entered wrong input")

if pepperoni == "y":
    if size == "s":
        bill +=2
    else:
        bill +=3

if cheese == "Y":
    bill += 1

print(f"your total bill is {bill}")