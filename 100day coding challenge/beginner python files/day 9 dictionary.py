# programming_dictionary = {"Bug": "An error in a program that prevents the program from running",
#                           "function": "a piece of code that you can call it any time",
#                           "loop": "The action of doing something over and over again"}
#
# print(programming_dictionary["Bug"])
#
# empty_dictionary = {}
# empty_dictionary["Bug"] = "A land, water or air borne insects"
#
# print(empty_dictionary)
#
# student_scores = {
#     'Harry': 88,
#     'Ron': 78,
#     'Hermione': 95,
#     'Draco': 75,
#     'Neville': 60
# }
#
# student_grades = {}
# student_grades["Harry"] = "Exceeds"
# student_grades["Ron"] = "Acceptable"
# student_grades["Hermione"] = "Outstanding"
# student_grades["Draco"] = "Acceptable"
# student_grades["Neville"] = "Fail"
#
# print(student_grades)

# nestinig lists and dictonaries
# travel_log = {
#     "France": ["Paris","Lille", "Grenoble"],
#     "Germany": ["Berlin", "Stuttgart"]
# }
# print(travel_log["France"][1]),
#
# nested_list = ["a", "b", ["c", "d"]]
# print(nested_list[2][1])

# nesting dictionary inside a dictionary
travel_log = {"France":{"cities_visited": ["Paris", "Lille", "Grenoble"],"total_visites": 8},
    "Germany": {"cities_visited": ["Berlin", "Stuttgart"],"total_visites": 10}
}

# how to print stuttgart form the travel log?
print(travel_log["Germany"]["cities_visited"][1])

#how do you clear a screen after a print statement or intput?
# print("hello")
# print("\n"*100)
# input("type something?")

