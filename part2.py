import turtle

"""PUT YOUR FUNCTIONS HERE"""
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


def draw_pumpkin(t, x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("darkorange")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_stem(t, x, y, radius):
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

def draw_eye(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.left(60)
    draw_polygon(t, 3, size)
    t.right(60)
    t.end_fill()

def draw_mouth(t, x, y, width):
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

# Create a turtle object
t = turtle.Turtle()

# Hide the turtle and set speed
t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
t.hideturtle()

# Create a window to draw in
# Create a new turtle screen and set its background color
screen = turtle.Screen()
screen.bgcolor("purple")
# Set the width and height of the screen
screen.setup(width=600, height=600)
# Clear the screen
t.clear()

"""PUT YOUR DRAW CALLS TO FUNCTIONS HERE"""
draw_pumpkin(t, 0, -100, 100)
draw_stem(t, -10, 150, 100)
draw_eye(t, -40, 40, 30)
draw_eye(t, 40, 40, 30)
draw_mouth(t, -50, -50, 100)

# Close the turtle graphics window when clicked
turtle.exitonclick()