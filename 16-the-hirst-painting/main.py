"""The Hirst Painting.

Creates a Damien Hirst-style spot painting with Turtle: a 10 x 10 grid
of coloured dots. In the course, the colours are extracted from a Hirst
image with the colorgram package. So this project runs anywhere, it
ships with a built-in palette in that same extracted format — a list of
(red, green, blue) tuples — and the optional colorgram extraction code
is kept below, commented out, for use with your own image.

To extract colours from an image instead:
    1. Install colorgram.py (see requirements.txt).
    2. Put an image (e.g. image.jpg) next to this file.
    3. Uncomment the extraction block and use its result as the palette.
"""

import random
import turtle

# --- Optional colorgram extraction (course version) -------------------
# import colorgram
# rgb_colors = []
# colors = colorgram.extract("image.jpg", 30)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
# color_list = rgb_colors

# Built-in extracted palette (same format colorgram produces), so the
# painting runs with no image file and no third-party packages.
color_list = [
    (202, 164, 110), (149, 75, 50), (222, 201, 136), (53, 93, 123),
    (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73),
    (47, 121, 86), (73, 43, 35), (145, 178, 149), (14, 98, 70),
    (232, 176, 165), (160, 142, 158), (54, 45, 50), (101, 75, 77),
    (183, 205, 171), (36, 60, 74), (19, 86, 89), (82, 148, 129),
    (147, 129, 149), (164, 74, 70), (129, 148, 60), (107, 104, 105),
    (219, 190, 188), (117, 99, 105), (51, 111, 148), (202, 186, 94),
    (150, 97, 48), (176, 192, 208),
]


def main():
    turtle.colormode(255)
    tim = turtle.Turtle()
    tim.speed("fastest")
    tim.penup()
    tim.hideturtle()
    tim.setheading(225)
    tim.forward(300)
    tim.setheading(0)
    number_of_dots = 100

    for dot_count in range(1, number_of_dots + 1):
        tim.dot(20, random.choice(color_list))
        tim.forward(50)
        if dot_count % 10 == 0:
            tim.setheading(90)
            tim.forward(50)
            tim.setheading(180)
            tim.forward(500)
            tim.setheading(0)

    screen = turtle.Screen()
    screen.exitonclick()


if __name__ == "__main__":
    main()
