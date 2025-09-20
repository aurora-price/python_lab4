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
draw_square(t, 100)
draw_circle(t, 50)
draw_polygon(t, 6, 50)

# Close the turtle graphics window when clicked
turtle.exitonclick()