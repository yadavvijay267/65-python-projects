import csv
from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, URL

app=Flask(__name__); app.config["SECRET_KEY"]="8BYkEfBA6O6donzWlSihBXox7C0sKR6b"
Bootstrap5(app)
CSV="cafes.csv"

class CafeForm(FlaskForm):
    cafe=StringField("Cafe name", validators=[DataRequired()])
    location=StringField("Cafe Location on Google Maps (URL)", validators=[DataRequired(), URL()])
    open_time=StringField("Opening Time e.g. 8AM", validators=[DataRequired()])
    close_time=StringField("Closing Time e.g. 5:30PM", validators=[DataRequired()])
    coffee_rating=SelectField("Coffee Rating", choices=["☕️","☕☕","☕☕☕","☕☕☕☕","☕☕☕☕☕"])
    wifi_rating=SelectField("Wifi Strength Rating", choices=["✘","💪","💪💪","💪💪💪","💪💪💪💪","💪💪💪💪💪"])
    power_rating=SelectField("Power Socket Availability", choices=["✘","🔌","🔌🔌","🔌🔌🔌","🔌🔌🔌🔌","🔌🔌🔌🔌🔌"])
    submit=SubmitField("Submit")

@app.route("/")
def home(): return render_template("index.html")

@app.route("/add", methods=["GET","POST"])
def add_cafe():
    form=CafeForm()
    if form.validate_on_submit():
        with open(CSV, mode="a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([form.cafe.data, form.location.data, form.open_time.data, form.close_time.data, form.coffee_rating.data, form.wifi_rating.data, form.power_rating.data])
        return redirect(url_for("cafes"))
    return render_template("add.html", form=form)

@app.route("/cafes")
def cafes():
    with open(CSV, newline="", encoding="utf-8") as f: rows=list(csv.reader(f))
    return render_template("cafes.html", cafes=rows)

if __name__=="__main__": app.run(debug=True)
