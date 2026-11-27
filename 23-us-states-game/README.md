# U.S. States Game

## What It Does
A geography quiz built with Turtle and pandas. A blank map of the United States is shown, and you type state names in the popup dialog. Each correctly guessed state is written onto the map at its location. Guess all 50 to win. Type `Exit` at any time to quit — the states you missed are saved to `states_to_learn.csv` so you can study them.

## How to Run
```
pip install -r requirements.txt
python main.py
```
Run it from inside this project folder so `50_states.csv` and `blank_states_img.gif` are found.

## About the Map Image
The game needs a blank U.S. states map image named `blank_states_img.gif` (725x491, the size used in the course). A simple plain placeholder GIF of the correct size is included so the file exists and the code structure is complete, but for the real game experience you should replace it with the actual blank states map GIF from the course resources (a map outline with no labels). The state coordinates in `50_states.csv` are the course's approximate coordinates for that map.

## Requirements
- Python 3.x
- pandas (see `requirements.txt`)
- A graphical display is required to run the game.
