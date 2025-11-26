# step 1 take the name inuputs
from itertools import count


def calculate_love_score():
    name1 = input("what is your name?")
    name2 = input("what is your companian name?")
    name1= name1.lower()
    name2= name2.lower()
    target_word1="true"
    target_word2="love"
    result ={}
    for letter in target_word1:
        count1 = name1.count(letter)
        count2 = name2.count(letter)
        total=count1+count2
        result[letter]=total
        # here in result.value, sum caluclates the values of the results
        # ex: results is t,r,u,e and value = 1,1,0,5
        total_sum1 = sum(result.values())
        print(f"counts for letters form true :{letter}: {result[letter]}" )
    print(f"Total (t + r + u + e): {total_sum1}")

    for letter in target_word2:
        count1 = name1.count(letter)
        count2 = name2.count(letter)
        total=count1+count2
        result[letter]=total
        total_sum2 = sum(result.values())
        print(f"counts for letters form true :{letter}: {result[letter]}")
    print(f"Total (t + r + u + e): {total_sum2}")
    print(f"your love score is {total_sum1}{total_sum2}")
# check number of times the letters in the word true occur
calculate_love_score()


# def calculate_love_score(name1, name2):
#     name1 = name1.lower()
#     name2 = name2.lower()
#     target_word1 = "true"
#     target_word2 = "love"
#
#     # Count letters in target_word1
#     result1 = sum(name1.count(c) + name2.count(c) for c in target_word1)
#     # Count letters in target_word2
#     result2 = sum(name1.count(c) + name2.count(c) for c in target_word2)
#
#     # Combine results as per requirement (e.g., concatenate or add)
#     love_score = int(str(result1) + str(result2))
#
#     print(love_score)
#

# calculate_love_score("Ameer", "sumyra")



