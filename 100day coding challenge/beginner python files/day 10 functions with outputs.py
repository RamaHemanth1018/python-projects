#challenge one add two parameters to the fucntion
# def format_name which accepts the response in either capital or small and convert them to all capitals

# def format_name(first_name,last_name):
#     first_name = input("what is your first name?\n").lower()
#     last_name = input("what is your last name? \n").lower()
#     f_name = first_name.title()
#     l_name = last_name.title()
#     # return f_name and l_name
#     return f"{f_name} {l_name}"
#
# print(format_name(first_name="f_name", last_name="l_name" ))

# challenge 2 leap year
#  To do: define function leap_year(year)
def leap_year(year):
    # To do: check if the given year is leap year or not and if the input year is leap year then return true else false
    if year % 4 == 0:
        if year % 100 ==0:
            if year % 400 ==0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# call the function
print(leap_year(2100))

# challenge 3 create coin toss using the same method
