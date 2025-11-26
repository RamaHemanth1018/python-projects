# def greet():
#   print("HI")
#   print("welcome to My Hotel")
#   print("What can i help you with")
#
# greet()
# a=5
# b=10
#
# def add():
#     addition = a+b
#     print(addition)
#
# add()
#
# # defining a fucntion that allows for inputs
# def greet_with_name(name):
#     print(f"hello {name}")
#     print(f"welcome to my hotel {name}")
#
# greet_with_name("hemanth")

# def life_in_weeks(age):
#     total_years =90
#     total_years *=52
#     age *=52
#     total_years = total_years - age
#     print(f"You have {int(total_years)} weeks left.")
#
# life_in_weeks(20)

def greet_with_name(name, location):
    print(f"hello {name}")
    print(f"How do you do {name}")
    print(f"is everything ok at {location}")

# keyword arguements style:
greet_with_name(location= "hyderabad", name= "hemanth" )

# normal multiple define and call style:
greet_with_name("hemanth", "hyderabad")

