import turtle
import random


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

class RandomWalk(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        turtle.colormode(255)
        self.angle = [0, 90, 180, 270]
        self.pensize(10)
        self.speed("fastest")
        self.walk()


    def walk(self):
        for _ in range(200):
            self.color(random_color())
            self.forward(30)
            self.setheading(random.choice(self.angle))


if __name__ == "__main__":
    walker = RandomWalk()
    walker.walk()
    screen = turtle.Screen()
    screen.exitonclick()