from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue"]


class Bricks:
    def __init__(self):
        self.all_bricks = []
        for row in range(5):
            for col in range(10):
                brick = Turtle()
                brick.shape("square")
                brick.color(COLORS[row])
                brick.penup()
                brick.shapesize(stretch_wid=1, stretch_len=3)
                brick.goto(-360 + col * 80, 250 - row * 30)
                self.all_bricks.append(brick)
