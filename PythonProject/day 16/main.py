
# from turtle import Turtle, Screen
# gibby = Turtle()
# gibby.shape("turtle")
# gibby.color("red")
# gibby.forward(20)
# gibby.penup()
# gibby.forward(20)
# gibby.pendown()
# gibby.forward(20)
# gibby.penup()
# gibby.forward(20)
# gibby.pendown()
# gibby.forward(20)
# my_screen = Screen()
# my_screen.screensize(300)
# my_screen.exitonclick()

from prettytable import PrettyTable
table = PrettyTable()
table.field_names = ["name", "age", "city", "occupation", "mariatial status", "no of wives/husbands" ]
table.add_rows(
    [
        ["Ameer", 25, "Thiruvanmaili", "software developer", "yes",3 ],
        ["Hemanth", 26, "hyderabad", "digital marketer", "no", 0],
        ["payal", 30, "hyderabad", "cloud consultant", "yes", 1],
        ["preethi", 24, "tirupati","cloud engineer", "yes", 1],
        ["mounika", 24, "tirupati","cloud engineer", "yes", 1],
    ]
)

# print(table)
print(table.get_string())