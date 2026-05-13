import turtle
from turtle import Screen, Turtle

screen = Screen()
tim = Turtle()


def move():
    tim.forward(100)

def forward():
    tim.forward(10)

def backward():
    tim.backward(10)

def counter_clockwise():
    tim.right(15)

def clockwise():
    tim.left(15)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.listen()
screen.onkey(key="space", fun=move)
screen.onkey(key="w", fun=forward)
screen.onkey(key="s", fun=backward)
screen.onkey(key="a", fun=counter_clockwise)
screen.onkey(key="d", fun=clockwise)
screen.onkey(key="c", fun=clear)

screen.exitonclick()

