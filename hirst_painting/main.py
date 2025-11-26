import random

import colorgram
from turtle import Turtle, Screen
# colors =  colorgram.extract('image.jpg', 5)
# rgb_color =[]
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     rgb_color.append(color)
#
# print(rgb_color)


color_list = [(33, 233, 232), (231, 233, 237), (236, 231, 234), (222, 232, 226), (208, 160, 82)]
my_screen = Screen()
my_screen.colormode(255)

turtle = Turtle()
turtle.hideturtle()
turtle.setheading(225)
turtle.penup()
turtle.forward(300)
turtle.setheading(0)
number_of_dots = 101

for dots in range (1, number_of_dots):
    turtle.dot(20, random.choice(color_list))
    turtle.forward(50)
    turtle.speed("fastest")

    if dots % 10 == 0:
        turtle.setheading(90)
        turtle.forward(50)
        turtle.setheading(180)
        turtle.forward(500)
        turtle.setheading(360)







my_screen = Screen()
my_screen.screensize(300,300)
my_screen.exitonclick()


