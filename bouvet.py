# pip install turtle
# tegner BOUVET med turtle

import turtle

t = turtle.Turtle()
t.speed(8)
t.pensize(4)
t.hideturtle()

screen = turtle.Screen()
screen.bgcolor("white")
screen.title("BOUVET")

def move(x, y):
    t.penup()
    t.goto(x, y)

def draw(x, y):
    t.pendown()
    t.goto(x, y)

sx = -220
sy = -40
h = 80

# B
x, y = sx, sy
move(x, y)
draw(x, y+h)
draw(x+40, y+h)
draw(x+50, y+70)
draw(x+50, y+55)
draw(x+40, y+40)
draw(x, y+40)
move(x+40, y+40)
draw(x+55, y+28)
draw(x+55, y+12)
draw(x+40, y)
draw(x, y)

# O
x = sx + 80
move(x, y)
draw(x, y+h)
draw(x+50, y+h)
draw(x+50, y)
draw(x, y)

# U
x = sx + 160
move(x, y+h)
draw(x, y)
draw(x+50, y)
draw(x+50, y+h)

# V
x = sx + 240
move(x, y+h)
draw(x+27, y)
draw(x+55, y+h)

# E
x = sx + 320
move(x+50, y+h)
draw(x, y+h)
draw(x, y)
draw(x+50, y)
move(x, y+40)
draw(x+40, y+40)

# T
x = sx + 400
move(x, y+h)
draw(x+50, y+h)
move(x+25, y+h)
draw(x+25, y)

turtle.done()
