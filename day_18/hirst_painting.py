    # import colorgram
    # colors = colorgram.extract('img.jpg', 20)
    #
    # colors_rgb = []
    # for i in range(len(colors)):
    #     color = (colors[i].rgb[0], colors[i].rgb[1], colors[i].rgb[2])
    #     colors_rgb.append(color)
    #
    # print(colors_rgb)

import turtle
from turtle import Screen
import random

turtle.colormode(255)
my_colors = [(224, 229, 235), (0, 0, 0), (198, 172, 117), (231, 241, 237), (158, 179, 194), (190, 163, 177), (159, 185, 175), (212, 203, 125), (177, 188, 211), (203, 181, 198), (168, 208, 178), (167, 200, 212), (115, 123, 181), (210, 182, 181), (157, 155, 91)]

screen = Screen()
turtle.hideturtle()
turtle.penup()
turtle.speed('fastest')

position_y = -230
position_x = -230

for i in range(10):
    turtle.teleport(position_x, position_y)
    position_y += 50
    for j in range(10):
        turtle.dot(20, (random.choice(my_colors)))
        turtle.fd(50)

screen.exitonclick()


