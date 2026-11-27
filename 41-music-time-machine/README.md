# Music Time Machine

Creates a Spotify playlist of the Billboard Hot 100 songs from a date you choose.

## What It Does
- Asks for a date in `YYYY-MM-DD` format.
- Scrapes the Billboard Hot 100 chart for that date with Requests and BeautifulSoup.
- Searches Spotify for each song (matching the chart year) using Spotipy.
- Creates a private Spotify playlist named `<date> Billboard 100` and adds every song it found.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Create a Spotify app at https://developer.spotify.com/dashboard and add `http://127.0.0.1:8080/callback` as a Redirect URI.
3. Copy `.env.example` to `.env` and fill in the keys below.
4. Run: `python main.py` and enter a date, for example `2000-08-12`.
5. On first run a browser window opens for Spotify login / authorisation.

Without Spotify credentials the program still scrapes and prints the chart, then skips playlist creation with a clear message.

## Requirements
- Python 3.8+
- Packages in `requirements.txt`: requests, beautifulsoup4, spotipy, python-dotenv

## Keys Needed
- `SPOTIPY_CLIENT_ID` — from your Spotify developer app
- `SPOTIPY_CLIENT_SECRET` — from your Spotify developer app
- `SPOTIPY_REDIRECT_URI` — optional, defaults to `http://127.0.0.1:8080/callback`
