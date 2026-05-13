from turtle import Turtle
FONT = ("Courier", 20, "normal")
with open ("data.txt") as file:
    high_score = file.readlines()

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0


        '''  new code from the day 24'''
        with open("data.txt") as self.file:
            self.high_score = int(self.file.read())
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 280)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score}  High score: {self.high_score}" , align="center", font= FONT)

    def increase_score(self):
        self.score += 1
        self.update_score()

    '''new code from the day 24 '''
    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", "w") as self.file:
                self.file.write(f"{self.high_score}")
        self.score = 0
        self.update_score()





    '''disabled code from the day 24 activity '''
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write(f"GAME OVER!", align="center", font= FONT)




