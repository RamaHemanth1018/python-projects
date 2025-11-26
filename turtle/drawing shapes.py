from turtle import Turtle, Screen
import random

gibby = Turtle()
gibby.shape("turtle")
gibby.color("green")

# for triangle in range(3):
#     gibby.forward(100)
#     gibby.right(120)
#
# gibby.forward(100)
# gibby.pencolor("red")
#
# for square in range(4):
#     gibby.right(90)
#     gibby.forward(100)
#
# for pentagon in range(5):
#     gibby.pencolor("blue")
#     gibby.right(72)
#     gibby.forward(100)
#
# for hexagon in range(6):
#     gibby.pencolor("violet")
#     gibby.right(60)
#     gibby.forward(100)
#
# for heptagon in range(7):
#     gibby.pencolor("brown")
#     gibby.right(51.4)
#     gibby.forward(100)
#
# for octagon in range(8):
#     gibby.pencolor("purple")
#     gibby.right(45)
#     gibby.forward(100)
#
# for nanogon in range(9):
#     gibby.pencolor("yellow")
#     gibby.right(40)
#     gibby.forward(100)
#
# for decagon in range(10):
#     gibby.pencolor("orange")
#     gibby.right(36)
#     gibby.forward(100)

# another way to draw different shapes
# colors = ["red", "green", "blue", "black", "purple", "yellow", "pink", "orange"]
# def draw_a_shape(sides):
#     angle = 360/(sides)
#     for _ in range (sides):
#         gibby.forward(100)
#         gibby.right(angle)
#
# for sides_of_shape in range(3,11):
#     gibby.color(random.choice(colors))
#     draw_a_shape(sides_of_shape)


screen = Screen()
screen.screensize(400,400)
screen.exitonclick()


