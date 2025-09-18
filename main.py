# name: (Kogee Dozier)
# Class: (CIS261)
# Movie Guide Part 1

def display_menu():
    """Function to display the heading and menu choices"""
    print("The Movie List program")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")
    print()


def create_movie_list():
    """Create and return a list with at least 3 movie titles"""
    return ["The Matrix", "Inception", "Interstellar"]


def display_movies(movie_list):
    """Display all movies in the list with numbers"""
    for i, movie in enumerate(movie_list, start=1):
        print(f"{i}. {movie}")
    print()


def add_movie(movie_list):
    """Add a title to the list"""
    movie = input("Enter movie name: ").strip()
    movie_list.append(movie)
    print(f"{movie} was added.\n")
    display_movies(movie_list)


def delete_movie(movie_list):
    """Delete a title from the list by number"""
    try:
        number = int(input("Enter movie number: "))
        if 1 <= number <= len(movie_list):
            movie = movie_list.pop(number - 1)
            print(f"{movie} was deleted.\n")
            display_movies(movie_list)
        else:
            print("Invalid movie number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


def main():
    """Main program function"""
    display_menu()
    movies = create_movie_list()

    while True:
        command = input("Command: ").lower().strip()
        if command == "list":
            display_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.\n")


if __name__ == "__main__":
    main()