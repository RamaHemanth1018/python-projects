# Loops
# import random
#
# fruits = ["apple", "mango", "orange"]
# random_fruits = random.choice(fruits)
# for fruits in fruits:
#     print(random_fruits)
    #if i give randomization to the list and use for loops
    #it will return single item at random but corresponding to the list range


#Highest score using sum function
# student_score = [180, 124, 165, 173, 189, 169, 146]
# total_score = sum(student_score)
# class_average = total_score/6
# print(total_score)
# print(class_average)

#Highest score without using sum function
# sum =0
# for score in student_score:
#     sum +=score
# print(sum)

# now what happen when i print only student_score in the for loop statement. Print and find out
# for score in student_score:
#     print(student_score)
#
# # similarly what happen if i print score from for loop?
# for score in student_score:
#     print(score)

# finding maximum value from the list without using max function
# max_value = student_score[0]
# for score in student_score:
    # if score > max_value:
    #     max_value = score
    #     print(max_value)

# finding maximum value from the list using max function
# print(max(student_score))

# for loops and the range()function
# sum =0
# for number in range(1, 101):
#     sum +=number
#     print(sum)

#write programm too that should print each number from range(1,101) and when divisible by 3 it should print fizz and divisible by 5 buzz

value = range(1,101)
for number in value:
    if number % 3 == 0 and number % 5 == 0:
        print("fizzbuzz")
    elif number %3 ==0:
        print("fizz")
    elif number %5 ==0:
        print("buzz")
    else:
        print(number)


