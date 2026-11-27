"""Escape the Maze - 100 Days of Code (Day 6).

This code is written for Reeborg's World (https://reeborg.ca), the
"Lost in a Maze" world - it does NOT run as a normal local script,
because functions such as move(), turn_left(), front_is_clear(),
right_is_clear(), wall_in_front(), wall_on_right() and at_goal()
are provided by the Reeborg's World environment, not by Python.

How to use it:
1. Open https://reeborg.ca/reeborg.html
2. Select the world "Maze" (Lost in a Maze).
3. Paste this file's solving code into the editor and press Run.

Strategy - the right-hand rule:
Follow the right-hand wall. Keep checking whether the path on your
right is clear; if it is, turn right and move. Otherwise move ahead
if the front is clear, and turn left when both right and front are
blocked. Following one wall consistently eventually leads to the goal.

Note: the first six moves before the loop handle the special case
where Reeborg starts in an open area with no wall on any side, which
would otherwise make the right-hand rule loop forever.
"""


def turn_right():
    turn_left()
    turn_left()
    turn_left()


# Fill the first area / get to a wall so the right-hand rule can start.
while front_is_clear():
    move()
turn_left()

while not at_goal():
    if right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()
