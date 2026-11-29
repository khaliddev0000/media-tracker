import httpx

def get_movie_name(movie_name):
    response = None
    try:  
        response = httpx.get(
            "http://localhost:8000/movie",
            params = {
                "name": movie_name
            }
        )
        response.raise_for_status()
    except httpx.HTTPError as exc:
        if ( response is None):
            return 500
        return exc.response.status_code
    else :
        return response.json() 

while True:
    movie = input('Enter the name of the movie you want: ').strip()
    if movie:
        break

data = get_movie_name(movie)
if (data == 500):
    print("Somthing went wrong")
elif (data == 404):
    print("Movie not found") 
else:
    print(f"Movie Title: {data["title"]}")
    print(f"Movie  original_language: {data[ "original_language"]}")
    print(f"Movie overview: {data["overview"]}")
    print(f"Publish date: {data["release_date"]}")







