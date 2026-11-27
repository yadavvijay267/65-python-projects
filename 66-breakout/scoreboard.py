from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.lives = 3
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_text()

    def update_text(self):
        self.clear()
        self.goto(-380, 260)
        self.write(f"Score: {self.score}  Lives: {self.lives}", font=("Arial", 14, "normal"))

    def add_point(self):
        self.score += 10
        self.update_text()

    def lose_life(self):
        self.lives -= 1
        self.update_text()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Arial", 24, "bold"))

    def win(self):
        self.goto(0, 0)
        self.write("YOU WIN!", align="center", font=("Arial", 24, "bold"))
