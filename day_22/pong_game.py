from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from score import Score
from line import  Line
import time

'''objects on the screen'''
screen = Screen()
paddle_right = Paddle((350, 0))
paddle_left = Paddle((-350, 0 ))
ball = Ball()
score = Score()
line = Line()


screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Ping Pong")
screen.tracer(0)


screen.listen()
screen.onkey(paddle_right.up, "Up")
screen.onkey(paddle_right.down, "Down")
screen.onkey(paddle_left.up, "w")
screen.onkey(paddle_left.down, "s")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    
    '''detect ball collision with the top and bottom  (width(x)=-400 : 400, height(y)=-300 : 300)'''
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()


    '''detect collision with the paddle_right'''
    if ball.distance(paddle_right) < 50 and ball.xcor() > 320:
        ball.bounce_x()
        ball.change_speed()

    '''detect collision with the paddle_left'''
    if ball.distance(paddle_left) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        ball.change_speed()

    '''detect collision with the R wall'''
    if ball.xcor() > 380:
        score.increase_score_l()
        ball.reset_position()

    '''detect collision with the L wall'''
    if ball.xcor() < -380:
        score.increase_score_r()
        ball.reset_position()


    if score.l_score == 10 or score.r_score == 10:
        game_is_on = False
        if score.l_score > score.r_score or score.l_score < score.r_score:
            score.game_over()

screen.exitonclick()