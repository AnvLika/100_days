from turtle import Turtle
import turtle as t
from turtle import Screen
import random
timmy = Turtle()


t.colormode(255)

timmy.shape("turtle")
timmy.color("red")
directions = [0, 90, 180, 270, 450, 540]

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color

timmy.penup()
# for i in range(4):
#     timmy.forward(100)
#     timmy.right(90)


'''draw the dashed line with 50 dashes'''
# for i in range(50):
#     timmy.down()
#     timmy.forward(5)
#     timmy.up()
#     timmy.forward(5)

'''draw the pentagon and square'''
# def random_figure(sides):
#     angle = 360 / sides
#     for _ in range(sides):
#         # timmy.color(random.choice(colors))
#         timmy.pensize(5)
#         timmy.forward(50)
#         timmy.right(angle)
#
# for i in range(3, 11):
#     random_figure(i)
#     timmy.color(random.choice(colors))


'''draw a random walk'''
for i in range(100):

    timmy.forward(15)
    timmy.setheading(random.choice(directions))
    timmy.color(random_color())
    timmy.pensize(random.randint(3,10))




screen = Screen()
screen.exitonclick()
