import httpx

def get_movie_name(movie_name):
    response = httpx.get(f"http://localhost:8000/movie?name={movie_name}")
    return response.json() 

print('Enter the name of the movie you want: ')
movie = input()
data = get_movie_name(movie)

print(f"Movie Title: {data["title"]}")
print(f"Movie  original_language: {data[ "original_language"]}")
print(f"Movie overview: {data["overview"]}")
print(f"Publish date: {data["release_date"]}")







