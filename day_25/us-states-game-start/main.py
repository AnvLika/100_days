import pandas as pd
import turtle

screen = turtle.Screen()
screen.title("U.S.states")
img = "blank_states_img.gif"
screen.addshape(img)
turtle.shape(img)

data = pd.read_csv("50_states.csv")
states = data["state"].to_list()
guessed_states = []

while len(guessed_states) < 50:
    textinput = screen.textinput(title=f"{len(guessed_states)}/50 States Correct",
                                    prompt="What's another state's name?").title()
    if textinput == "Exit":
        missing_states = [state for state in states if state not in guessed_states]
        new_data = pd.DataFrame(missing_states, columns=["state"])
        new_data.to_csv("missing_states.csv",index=False)
        break

    if textinput in states:
        state_data = data[data.state == textinput]
        x = int(state_data.x.item())
        y = int(state_data.y.item())
        state_text = turtle.Turtle()
        state_text.penup()
        state_text.hideturtle()
        state_text.goto(x, y)
        state_text.write(textinput)  # Можно добавить font=("Courier", 8, "normal")


screen.mainloop()
