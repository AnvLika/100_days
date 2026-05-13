from turtle import Turtle
FONT = ("Courier", 30, "normal")

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.r_score = 0
        self.l_score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 250)
        self.write(f"{self.l_score}    :    {self.r_score}", align="center", font=FONT)
        self.update_score()

    def update_score(self):
        self.write(f"{self.l_score}    :    {self.r_score}", align="center",
                   font= FONT)

    def increase_score_r(self):
        self.r_score += 1
        self.clear()
        self.update_score()

    def increase_score_l(self):
        self.l_score += 1
        self.clear()
        self.update_score()

    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER!", align="center",
                font= FONT)




