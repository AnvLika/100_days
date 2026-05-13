from turtle import Screen, Turtle

START = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90; DOWN = 270; RIGHT = 0; LEFT = 180


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    '''create a snake object from 3 segments one next to other'''
    def create_snake(self):
        for position in START:
            self.add_segments(position)


    def add_segments(self, position):
        segment = Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def extend_segments(self):
        self.add_segments(self.segments[-1].position())

    def snake_reset(self):
        for segment in self.segments:
            segment.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]


    '''move the snake'''
    def move(self):
         for seg_n in range(len(self.segments) - 1, 0, -1):
             '''get coordinates of the previous segment'''
             new_x = self.segments[seg_n - 1].xcor()
             new_y = self.segments[seg_n - 1].ycor()
             '''move the segment to coordinates we get from the previous segment'''
             self.segments[seg_n].goto(new_x, new_y)
         '''moves the first segment'''
         self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)





