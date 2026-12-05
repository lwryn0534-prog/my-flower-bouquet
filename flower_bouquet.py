import turtle
import math

screen = turtle.Screen()
screen.setup(800, 700)
screen.bgcolor("#fff0f5")
screen.title("My Flower Bouquet")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def line(x1, y1, x2, y2, color, width=3):
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.pensize(width)
    t.pencolor(color)
    t.goto(x2, y2)

def flower(x, y, color):
    for angle in range(0, 360, 45):
        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.forward(20)
        t.pendown()
        t.dot(30, color)

    t.penup()
    t.goto(x, y)
    t.dot(22, "#f9d66b")

# Flower stems
flowers = [
    (-120, 120, "#ff8fbd"),
    (0, 190, "#ffffff"),
    (120, 120, "#ffb6d5"),
    (-65, 40, "#ffffff"),
    (65, 40, "#ff8fbd")
]

for x, y, color in flowers:
    line(x, y, 0, -170, "#568b63", 5)
    flower(x, y, color)

# Bouquet wrapping
t.penup()
t.goto(-170, -90)
t.pendown()
t.color("#d9a7bc", "#f5dce8")
t.begin_fill()
t.goto(170, -90)
t.goto(65, -300)
t.goto(-65, -300)
t.goto(-170, -90)
t.end_fill()

# Ribbon
t.penup()
t.goto(0, -205)
t.dot(35, "#c66b91")

t.penup()
t.goto(-10, -205)
t.pendown()
t.color("#c66b91", "#e99bb9")
t.begin_fill()
t.goto(-75, -245)
t.goto(-65, -175)
t.goto(-10, -205)
t.end_fill()

t.penup()
t.goto(10, -205)
t.pendown()
t.begin_fill()
t.goto(75, -245)
t.goto(65, -175)
t.goto(10, -205)
t.end_fill()

t.penup()
t.goto(0, -340)
t.color("#b85c83")
t.write("A bouquet made with love",
        align="center", font=("Arial", 17, "bold"))

turtle.done()
