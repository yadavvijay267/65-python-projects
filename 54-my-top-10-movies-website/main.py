import os, requests
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FloatField
from wtforms.validators import DataRequired

TMDB_API_KEY=os.getenv("TMDB_API_KEY","YOUR_TMDB_API_KEY_HERE")
TMDB_SEARCH="https://api.themoviedb.org/3/search/movie"
TMDB_DETAILS="https://api.themoviedb.org/3/movie"
IMG_BASE="https://image.tmdb.org/t/p/w500"

app=Flask(__name__); app.config["SECRET_KEY"]="8BYkEfBA6O6donzWlSihBXox7C0sKR6b"
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///movies.db"
Bootstrap5(app); db=SQLAlchemy(app)

class Movie(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    title=db.Column(db.String(250), unique=True, nullable=False)
    year=db.Column(db.Integer, nullable=False)
    description=db.Column(db.String(500), nullable=False)
    rating=db.Column(db.Float, nullable=True)
    review=db.Column(db.String(250), nullable=True)
    img_url=db.Column(db.String(250), nullable=False)

class FindMovieForm(FlaskForm):
    title=StringField("Movie Title", validators=[DataRequired()]); submit=SubmitField("Add Movie")
class RateMovieForm(FlaskForm):
    rating=FloatField("Your Rating Out of 10 e.g. 7.5", validators=[DataRequired()])
    review=StringField("Your Review", validators=[DataRequired()]); submit=SubmitField("Done")

with app.app_context(): db.create_all()

@app.route("/")
def home():
    movies=Movie.query.order_by(Movie.rating.desc()).all()
    for i, m in enumerate(movies): m.ranking=len(movies)-i
    return render_template("index.html", movies=movies)

@app.route("/add", methods=["GET","POST"])
def add_movie():
    form=FindMovieForm()
    if form.validate_on_submit():
        params={"api_key":TMDB_API_KEY,"query":form.title.data}
        try: results=requests.get(TMDB_SEARCH, params=params, timeout=10).json().get("results",[])
        except Exception: results=[]
        return render_template("select.html", options=results)
    return render_template("add.html", form=form)

@app.route("/find")
def find_movie():
    movie_id=request.args.get("id")
    if movie_id:
        data=requests.get(f"{TMDB_DETAILS}/{movie_id}", params={"api_key":TMDB_API_KEY}, timeout=10).json()
        movie=Movie(title=data["title"], year=int(data["release_date"].split("-")[0]), img_url=f"{IMG_BASE}{data['poster_path']}", description=data["overview"])
        db.session.add(movie); db.session.commit()
        return redirect(url_for("rate_movie", id=movie.id))
    return redirect(url_for("home"))

@app.route("/edit", methods=["GET","POST"])
def rate_movie():
    form=RateMovieForm(); movie_id=request.args.get("id"); movie=Movie.query.get(movie_id)
    if form.validate_on_submit():
        movie.rating=float(form.rating.data); movie.review=form.review.data; db.session.commit(); return redirect(url_for("home"))
    return render_template("edit.html", form=form, movie=movie)

@app.route("/delete")
def delete_movie():
    movie=Movie.query.get(request.args.get("id"))
    if movie: db.session.delete(movie); db.session.commit()
    return redirect(url_for("home"))

if __name__=="__main__": app.run(debug=True)
