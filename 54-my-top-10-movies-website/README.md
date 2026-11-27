# My Top 10 Movies Website

## What It Does
Flask + SQLAlchemy + WTForms site from the course for ranking your top movies. Search a title (via The Movie Database / TMDB API), pick the right result, and the app saves its year, poster and overview to a SQLite database. You then rate it out of 10 and write a review; the home page lists movies ranked by rating, and each can be edited or deleted.

## How to Run
```bash
pip install -r requirements.txt
cp .env.example .env   # put your TMDB API key in .env
python main.py
# open http://127.0.0.1:5000/
```
The database (`movies.db`) is created automatically on first run and starts empty — add movies through the Add Movie page. That empty start is intentional, matching the course.

## Requirements
Python 3.10+, packages in `requirements.txt`: flask, bootstrap-flask, flask-sqlalchemy, flask-wtf, requests, python-dotenv.

## API Key (.env)
- `TMDB_API_KEY` — free key from https://www.themoviedb.org/settings/api (placeholder in `.env.example`; never commit a real key).
