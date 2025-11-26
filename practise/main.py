# Given this nested list, use indexing to grab the word "hello"
lst = [1,2,[3,4],[5,[100,200,['hello']],23,11],1,7]
print(lst[3][1][2])

# Given this nested dictionary grab the word "hello"
d = {'k1':[1,2,3,{'tricky':['oh','man','inception',{'target':[1,2,3,'hello']}]}]}
print(d['k1'][3]['tricky'][3]['target'][3])
# Explanation:
# d['k1'] accesses the list under key 'k1'.
# [3] accesses the fourth element in that list, which is a dictionary with key 'tricky'.
# ['tricky'] accesses its value, a list.
# [3] accesses the fourth item in that list, another dictionary with key 'target'.
# ['target'] accesses its list.
# [3] accesses the fourth element in that list, which is the string "hello".

def get_user_domain(email):
    # email = input("type your email id")
    domain = [email.split("@")]
    print(f"for the email: {email}, the domain name is: {domain[0][1]}")

get_user_domain("rama@user.com")

# Create a function that counts the number of times the word "dog" occurs in a string. Again ignore edge cases.
def findDog(statement):
    finding_dog = statement.split()
    for s in finding_dog:
        if "dog" in s:
            print(True)
        else:
            print(False)

findDog('Is there a dog here?')

# Create a function that counts the number of times the word "dog" occurs in a string

def countDog(statement):
    split = statement.split()
    counting_dogs = split.count("dog")
    print(counting_dogs)

countDog("This dog runs faster than the other dog dude! so may dog here")


