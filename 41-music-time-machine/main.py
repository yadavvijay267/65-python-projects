import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()
BILLBOARD_URL = "https://www.billboard.com/charts/hot-100/"


def get_billboard_songs(date):
    """Scrape the Billboard Hot 100 chart for date (YYYY-MM-DD)."""
    url = BILLBOARD_URL + date
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    titles = soup.select("li ul li h3")
    return [t.get_text().strip() for t in titles]


def main():
    date = input("Which year do you want to travel to? Type the date as YYYY-MM-DD: ").strip()
    songs = get_billboard_songs(date)
    if not songs:
        print("No songs found. Billboard page layout may have changed.")
        return
    print(f"Found {len(songs)} songs for {date}:")
    for i, s in enumerate(songs, 1):
        print(f"{i}. {s}")

    client_id = os.getenv("SPOTIPY_CLIENT_ID")
    client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
    redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI", "http://127.0.0.1:8080/callback")
    if not client_id or client_id == "your_spotify_client_id":
        print("\nSpotify credentials not set in .env - skipping playlist creation.")
        print("Copy .env.example to .env and fill in SPOTIPY_CLIENT_ID / SPOTIPY_CLIENT_SECRET.")
        return

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=client_id, client_secret=client_secret,
        redirect_uri=redirect_uri, scope="playlist-modify-private",
        show_dialog=True, cache_path=".cache"))
    user_id = sp.current_user()["id"]
    year = date.split("-")[0]
    song_uris = []
    for song in songs:
        result = sp.search(q=f"track:{song} year:{year}", type="track", limit=1)
        try:
            song_uris.append(result["tracks"]["items"][0]["uri"])
            print(f"Found on Spotify: {song}")
        except (IndexError, KeyError):
            print(f"Skipped (not found on Spotify): {song}")
    playlist = sp.user_playlist_create(user=user_id, name=f"{date} Billboard 100", public=False)
    if song_uris:
        sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)
    print(f"Playlist created: {playlist['name']} with {len(song_uris)} songs.")


if __name__ == "__main__":
    main()
