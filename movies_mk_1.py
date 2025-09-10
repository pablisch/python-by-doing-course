movies = []

NO_MOVIES_PROMPT = "There are currently no movies to view or search for.\nChoose from the following:\n(a) - Add a movie\n(q) - Quit the app\n"
MENU_PROMPT = "Choose from the following:\n(v) - View all movies\n(a) - Add a movie\n(s) - Search movies by title\n(q) - Quit the app\n"

def select():
    if len(movies) == 0:
        return input(NO_MOVIES_PROMPT)
    else:
        return input(MENU_PROMPT)

def display():
    if len(movies) == 0:
        print("There are no movies to display.\n")
    else:
        print(f"\nWe found {len(movies)} film{'s' if len(movies) != 1 else ''}:")
        list_movies(movies)

def search():
    if len(movies) == 0:
        print("There are no movies to search through. Try adding a movie first.\n")
        return
    searchString = input("\nSearch for what? ")
    found_movies = []
    for movie in movies:
        if searchString.lower() in movie["title"].lower():
            found_movies.append(movie)
    if len(found_movies) == 0:
        print(f"\nNo movies were found matching your search for '{searchString}'\n")
    else:
        print(f"\n{len(found_movies)} movie{'s' if len(found_movies) != 1 else ''} match{'es' if len(found_movies) == 1 else ''} your search for '{searchString}'")
        list_movies(found_movies)


def list_movies(movie_list):
    for index, movie in enumerate(movie_list):
        print(f"{index + 1}: {movie['title']} by {movie['director']} ({movie['year']})")
    print()


def add_movie():
    title = input("\nOK, let's add a movie to the collection!\nTitle: ")
    director = input("Director: ")
    year = input("Year: ")
    movies.append({
        "title": title,
        "director": director,
        "year": year
    })
    print(f"\n'{title}' has been added to the collection.\n")

user_options = {
    "v": display,
    "view": display,
    "a": add_movie,
    "add": add_movie,
    "s": search,
    "search": search,
}

def menu():
    selection = select()

    while selection != 'q':
        if selection in user_options:
            user_options[selection]()
        else:
            print("Available options are (v)iew movies, (a)dd movie, (s)earch movies or (q)uit")
        selection = select()

menu()