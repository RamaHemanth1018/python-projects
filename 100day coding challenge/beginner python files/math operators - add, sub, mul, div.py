# multiplication of numbers in a range
# mul_value = 1
# for number in range(1, 11):
#     mul_value *= number
#     print(mul_value)
#
# # multiplication of numbers in a list
# list_1= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# mul_value = 1
# for number in list_1:
#     mul_value *= number
#     print(mul_value)

# subtraction of numbers from initial position for a range
# sub_value =0
# for number in range(1,11):
#     sub_value -= number
#     print(sub_value)

# subtaction of numbers form final and initial position from a list
# list = [1,2,3,4,5]
# sub_value =list[-1]
# for number in list[:-1]:
#     sub_value -= number
#     print(sub_value)

# sub_value =list[0]
# for number in list[1:]:
#     sub_value -= number
#     print(sub_value)

# division of numbers from the list
# div_value = list[0]
# for number in list[1:]:
#     if number!= 0:
#      div_value /= number
#     print(div_value)


# division of numbers from a range
# method 1 sequential division
# div_value = 1
# for num in range(2,11):
#     if num !=0:
#         div_value /= num
#         print(div_value)

# method 2 starting with largest number
# div_value = 10
# for num in range(1,10):
#     if num !=0:
#         div_value /= num
#         print(div_value)

# method 3 converting the range to list and using the same division code used in lists
# numbers = list(range(1,11))
# div_value = numbers[0]
# for num in numbers[1:]:
#         div_value /= num
#         print(div_value)

age=25
total_years = 90
total_weeks = total_years * 52.1429
total_years = total_weeks
age *= 52.1429
total_life = total_years - age
# print(age)
# print(total_years)
print(f"You have {total_life} weeks left.")

