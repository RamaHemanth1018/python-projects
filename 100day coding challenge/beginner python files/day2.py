# subscripting
print("ramahemanth" [0])

# integer
print(123 + 123)

#large integer
print(123_456_789)

#float
print(3.145678)

# boolean
print(True)
print(False)

print(len("123456"))

# finding the type of data
print(type(1234))
print(type("hello"))
print(type(649.79))

# converting int to string to concatenate
# print("number of letters in your name " + len(input("enter your name"))) when we run this code which is commented out it will show an type error saying it cant concatenate str and int
# it shows that error because lenght of the name is a whole number and concatenation can only be done between strings

name = input("enter your name")
length = len(name)
print("number of letters in your name " + str(length))

#Mathematical operations
print(12+4)
print(7-3)
print(7*3)
print(7/3)
print(7**3)

#challenge question what will be the outcome of this code
print(3*3+3/3-3)

# calculate bmi
height = 1.65
weight = 84

bmi = weight/(height**2)
print(bmi)

#rounding up decimal to whole number or reducing the numbers after the decimal
print(round(bmi))
print(round(bmi, 2))

# f-strings
score = 0
height = 1.67
is_winning = True
print(f"your soore is ={score}, your height is {height}, your winnings is {is_winning}")

#tip calculator
print("welcome to the tip calculator")
total_bill = float(input("what was the total_bill?\n"))
tip_amount = int(input("How much tip would you like ot give? " + "10, 12 or 15?"))
tip_percentage = (total_bill * (tip_amount/100))
split = int(input("How many people to split the bill?"))
total = (tip_percentage + total_bill)/split
final_amount = round(total, 2)
print(f"Each person should pay: {final_amount}")
