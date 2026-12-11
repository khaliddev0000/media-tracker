from fastapi import FastAPI, HTTPException
from sqlmodel import Field, SQLModel, Session, create_engine
from sqlalchemy.exc import IntegrityError, OperationalError
import httpx
import os

TMDB_TOKEN = os.getenv("TMDB_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
app = FastAPI()

engine = create_engine(DATABASE_URL)

class User(SQLModel):
    username : str
    email : str
    password : str

class UserDB(User, table=True):
    __tablename__ = "users"
    id : int | None = Field(default=None, primary_key=True)
SQLModel.metadata.create_all(engine)
@app.get("/")
def greeting():
    return {"Welcome":"to khalid's Media Tracker"}


@app.post("/signup")
def sign_in(user: User):
    user_db = UserDB.model_validate(user)
    with Session(engine) as s:
        try:
            s.add(user_db)
            s.commit()
        except OperationalError:
            raise HTTPException(status_code=500, detail="Database connection error") 
        except IntegrityError:
            raise HTTPException(status_code=400, detail="Username or email already exists")
    return "You are saved successfully"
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

    data = results[0:5]
    movies = []
    for m in data:
        movie = {
        "title": m.get("title", "Unknown"),
        "original_language": m.get("original_language", "Unknown"),
        "overview": m.get( "overview", "Unknown"),
        "release_date": m.get("release_date", "Unknown")
        }
        movies.append(movie)
    return movies




