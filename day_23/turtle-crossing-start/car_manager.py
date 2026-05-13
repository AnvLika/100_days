from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

#
# class CarManager(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.color(random.choice(COLORS))
#         self.penup()
#         self.shape("square")
#         self.shapesize(stretch_wid=1, stretch_len=3)
#         pos_x = 300
#         pos_y = random.randint(-200, 200)
#         self.goto(pos_x, pos_y)
#         self.car_move()
#
#
#     def car_move(self):
#         new_x = self.xcor() - MOVE_INCREMENT
#         self.goto(new_x, self.ycor())
#


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        # Чтобы машин не было слишком много, создаем новую только каждый 6-й раз
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)
            self.all_cars.append(new_car)

    def move_cars(self):
        """Двигает все созданные машины справа налево."""
        for car in self.all_cars:
            car.backward(self.car_speed)

    def level_up(self):
        """Увеличивает скорость машин при переходе на новый уровень."""
        self.car_speed += MOVE_INCREMENT

