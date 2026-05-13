from turtle import Turtle, Screen
import random
screen = Screen()
screen.setup(width=500 , height=400)
is_race_on = False
bet = screen.textinput("Make your bet", prompt="What is your winner? 🔴 🟠 🟡 🟢 🔵 🟣")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_position = [-70, -40, -10, 20, 50, 80]
all_turtles = []



for turtle_index in range(6):
    tim = Turtle(shape="turtle")
    tim.penup()
    tim.goto(x=-230, y= y_position[turtle_index])
    tim.color(colors[turtle_index])
    all_turtles.append(tim)



if bet:
    is_race_on = True

while is_race_on:
    for t in all_turtles:
        if t.xcor() > 230:
            is_race_on = False
            winner = t.pencolor()
            if winner == bet:
                print("you won")
            else:
                print(f"you lost, the {winner} wins!")

        r_move = random.randint(0, 10)
        t.forward(r_move)



screen.exitonclick()