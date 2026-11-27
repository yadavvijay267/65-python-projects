# Escape the Maze

## What It Does
Solves the "Lost in a Maze" world in Reeborg's World using the right-hand rule: the robot follows the wall on its right side until it reaches the goal. The solution defines `turn_right()` as three left turns, first walks forward until it reaches a wall (so the rule works even when the robot starts in an open area with no wall nearby, which would otherwise loop forever), then repeatedly: turn right and move if the right side is clear, move ahead if the front is clear, otherwise turn left.

## How to Run
This project does **not** run with `python3 main.py` on your computer. The functions it calls - `move()`, `turn_left()`, `front_is_clear()`, `right_is_clear()`, and `at_goal()` - are provided by Reeborg's World, not by Python, so running it locally will raise a `NameError`.

Instead:
1. Open https://reeborg.ca/reeborg.html in a browser.
2. Select the **Maze** (Lost in a Maze) world.
3. Paste the code from `main.py` into the Reeborg editor.
4. Press **Run** and watch the robot follow the right-hand wall to the goal.

The file still passes a Python syntax check (`python3 -m py_compile main.py`).

## Requirements
- A web browser with access to Reeborg's World (https://reeborg.ca)
- No Python packages are needed, so there is no `requirements.txt`.
