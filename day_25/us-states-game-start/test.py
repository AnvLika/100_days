import pandas as pd


data = pd.read_csv("50_states.csv")
states = data.state.to_list()
# print(data)
# print(states)

state_guess = input("state")

if state_guess in states:
    x = (data.x[data.state == state_guess])
    y = (data[data.state == state_guess])
    print("here is the sytates ", state_guess, x,y)


else:
    print("no such state")

