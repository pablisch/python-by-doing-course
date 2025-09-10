from typing import Iterator
# dunder stands for double underscore
# Dunder methods are also called magic methods, and they are used in classes to enable built-in methods to operate on class properties, e.g. __len__() for len()

# The example below will use the Movie and Movie_collection classes. I use this as in this early stage of learning, I was unsure how to manage the Movie_collection class. I wanted it to be a list of Movies objects with methods - I could not see how to make the Movie_collection object a list but the dunder methods solve this problem by allowing me to apply built-in functions to the Movie_collection.movies property
class Movie:
    def __init__(self, name, director, year):
        self.name = name
        self.director = director
        self.year = year

jaws = Movie("Jaws", "Steven Spielberg", 1975)
shrek = Movie("Shrek", "Andrew Adamson", 2001)

class MovieCollection:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie: Movie) -> None:
        self.movies.append(movie)

    def add_movies(self, movie_list: list[Movie]) -> None:
        for movie in movie_list:
            self.add_movie(movie)

    def __len__(self) -> int:
        return len(self.movies)

    def __getitem__(self, index: int) -> Movie:
        return self.movies[index]

    def __iter__(self) -> Iterator[Movie]:
        return iter(self.movies)

    def __contains__(self, movie: Movie) -> bool:
        return movie in self.movies

    def __repr__(self) -> str:
        return f"<MovieCollection({len(self)} movies)>"

    def display_movie_info(self, index: int) -> None:
        movie = self.movies[index]
        print(f"{movie.name} ({movie.year}) directed by {movie.director}")

movies = MovieCollection()
movies.add_movies([jaws, shrek])

print(movies.__len__())
print(movies.__getitem__(0).name)
movies.display_movie_info(0)


