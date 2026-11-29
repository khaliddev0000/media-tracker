from fastapi import FastAPI, HTTPException
import httpx
import os

TMDB_TOKEN = os.getenv("TMDB_TOKEN")
app = FastAPI()

@app.get("/")
def greeting():
    return {"Welcome":"to khalid's Media Tracker"}

@app.get("/movie")
def get_movie_name(name: str):
    url = 'https://api.themoviedb.org/3/search/movie'
    try:
        response = httpx.request(
            'GET',
            url,
            params={
                "query":name
            },
            headers={
                "Authorization": f"Bearer {TMDB_TOKEN}",
                "accept":"application/json" 
            }
        )
        response.raise_for_status()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=500, detail="Something went wrong")

    results = response.json().get("results")
    if not results :
        raise HTTPException(status_code=404, detail="Movie not found")
    data = results[0]
    movie_info = {
        "title": data["title"],
        "original_language": data["original_language"],
        "overview": data["overview"],
        "release_date": data["release_date"],
    }
    return movie_info
