from turtle import Turtle, Screen
from randomwalk import random_color


screen = Screen()
screen.colormode(255)
gibby = Turtle()
gibby.shape("turtle")
gibby.color("green")
for i in range(72):
    gibby.left(5)
    gibby.circle(70)
    gibby.speed("fastest")
    gibby.color(random_color())



screen = Screen()
screen.screensize(400,400)
screen.exitonclick()