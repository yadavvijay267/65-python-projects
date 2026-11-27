from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_direction = 10
        self.y_direction = 10
        self.move_speed = 0.05

    def move(self):
        self.goto(self.xcor() + self.x_direction, self.ycor() + self.y_direction)

    def bounce_y(self):
        self.y_direction *= -1

    def bounce_x(self):
        self.x_direction *= -1

    def reset_position(self):
        self.goto(0, 0)
        self.bounce_y()
