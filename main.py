import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇
response=requests.get(URL)
web=response.text

soup=BeautifulSoup(web,"html.parser")

movies=soup.find_all("h3",class_="title")

movie_titles=[movie.get_text() for movie in movies]
top_movies=movie_titles[::-1]

with open("top_movies.txt", "w", encoding="utf-8") as file:
    for movie in top_movies:
        file.write(f"{movie}\n")