import random
from flask import Flask
app=Flask(__name__)
answer=random.randint(0,9)
GIF_HOME="https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif"
GIF_HIGH="https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif"
GIF_LOW="https://media.giphy.com/media/Dh5q0sShxgp13/giphy.gif"
GIF_CORRECT="https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif"

@app.route("/")
def home():
    return f'<h1>Guess a number between 0 and 9</h1><img src="{GIF_HOME}" width="300"><p>Visit /&lt;number&gt; to guess, e.g. /5</p>'

@app.route("/<int:guess>")
def check(guess):
    global answer
    if guess>answer: return f'<h1 style="color:purple">Too high, try again!</h1><img src="{GIF_HIGH}" width="300">'
    if guess<answer: return f'<h1 style="color:red">Too low, try again!</h1><img src="{GIF_LOW}" width="300">'
    result=f'<h1 style="color:green">You found me!</h1><img src="{GIF_CORRECT}" width="300">'
    answer=random.randint(0,9)  # new round
    return result

if __name__=="__main__": app.run(debug=True)
