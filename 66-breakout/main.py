from turtle import Screen
from paddle import Paddle
from ball import Ball
from bricks import Bricks
from scoreboard import Scoreboard
import time


def main():
    screen = Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor("black")
    screen.title("Breakout")
    screen.tracer(0)
    paddle = Paddle((0, -250))
    ball = Ball()
    bricks = Bricks()
    scoreboard = Scoreboard()
    screen.listen()
    screen.onkey(paddle.go_left, "Left")
    screen.onkey(paddle.go_right, "Right")
    game_on = True
    while game_on:
        time.sleep(ball.move_speed)
        screen.update()
        ball.move()
        if ball.xcor() > 380 or ball.xcor() < -380:
            ball.bounce_x()
        if ball.ycor() > 280:
            ball.bounce_y()
        if ball.ycor() < -280:
            scoreboard.lose_life()
            ball.reset_position()
            if scoreboard.lives <= 0:
                scoreboard.game_over()
                game_on = False
        if abs(ball.xcor() - paddle.xcor()) < 60 and -240 < ball.ycor() < -220 and ball.y_direction < 0:
            ball.bounce_y()
        for brick in bricks.all_bricks[:]:
            if ball.distance(brick) < 35:
                bricks.all_bricks.remove(brick)
                brick.hideturtle()
                scoreboard.add_point()
                ball.bounce_y()
                if not bricks.all_bricks:
                    scoreboard.win()
                    game_on = False
                break
    screen.exitonclick()


if __name__ == "__main__":
    main()
