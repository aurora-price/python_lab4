import turtle
import random

"""PUT YOUR FUNCTIONS HERE"""


def draw_star(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


def draw_sky(t, num_stars):
    for _ in range(num_stars):
        x = random.randint(-300, 300)
        y = random.randint(100, 300)
        size = random.randint(10, 30)
        draw_star(t, x, y, size)


def draw_square(t, length):
    for _ in range(4):
        t.forward(length)
        t.left(90)


def draw_circle(t, radius):
    t.circle(radius)


def draw_polygon(t, sides, length):
    angle = 360 / sides
    for _ in range(sides):
        t.forward(length)
        t.left(angle)


def draw_pumpkin_1(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("darkorange")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


def draw_stem_1(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.right(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.left(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.end_fill()


def draw_eye_1(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.left(60)
    draw_polygon(t, 3, size)
    t.right(60)
    t.end_fill()


def draw_mouth_1(t, x, y, width):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.left(120)
    for _ in range(5):
        t.forward(width // 5)
        t.left(120)
        t.forward(width // 5)
        t.right(120)
    t.end_fill()


def draw_pumpkin_2(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("darkorange")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


def draw_stem_2(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.left(150)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.left(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.end_fill()


def draw_eye_2(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    draw_polygon(t, 3, size)
    t.end_fill()


def draw_mouth_2(t, x, y, width):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.left(300)
    for _ in range(5):
        t.forward(width // 5)
        t.left(120)
        t.forward(width // 5)
        t.right(120)
    t.end_fill()


def draw_pumpkin_3(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("darkorange")
    t.begin_fill()
    t.right(120)
    t.circle(radius)
    t.end_fill()


def draw_stem_3(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.right(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.left(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.end_fill()


def draw_eye_3(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    draw_polygon(t, 3, size)
    t.end_fill()


def draw_mouth_3(t, x, y, width):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.right(60)
    for _ in range(5):
        t.forward(width // 5)
        t.left(120)
        t.forward(width // 5)
        t.right(120)
    t.end_fill()


# Create a turtle object
t = turtle.Turtle()

# Hide the turtle and set speed
t.speed(0)  # 1 is slow, 10 is fast, 0 is instant
t.hideturtle()

# Create a window to draw in
# Create a new turtle screen and set its background color
screen = turtle.Screen()
screen.bgcolor("black")
# Set the width and height of the screen
screen.setup(width=600, height=600)
# Clear the screen
t.clear()

"""PUT YOUR DRAW CALLS TO FUNCTIONS HERE"""
draw_pumpkin_1(t, -150, -250, 100)
draw_stem_1(t, -160, 0, 100)
draw_eye_1(t, -190, -100, 30)
draw_eye_1(t, -110, -100, 30)
draw_mouth_1(t, -190, -150, 80)

draw_pumpkin_2(t, 0, -250, 80)
draw_stem_2(t, 80, -130, 100)
draw_eye_2(t, 30, -180, 25)
draw_eye_2(t, 80, -180, 25)
draw_mouth_2(t, 40, -225, 60)

draw_pumpkin_3(t, 250, -200, 100)
draw_stem_3(t, 265, -200, 100)
draw_eye_3(t, 200, -260, 30)
draw_eye_3(t, 275, -260, 30)
draw_mouth_3(t, 210, -300, 80)

draw_sky(t, 30)

# Close the turtle graphics window when clicked
turtle.exitonclick()