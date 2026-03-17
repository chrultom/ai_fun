def load_names(filename):
    """Load existing names from file with ages"""
    names_dict = {}
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f.readlines():
                parts = line.strip().split(';')
                if len(parts) == 2:
                    names_dict[parts[0]] = int(parts[1])
    except FileNotFoundError:
        pass
    return names_dict

def load_movies(filename):
    """Load movies from file"""
    movies = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f.readlines():
                parts = line.strip().split(';')
                if len(parts) == 2:
                    title, age = parts[0], int(parts[1])
                    movies.append({'title': title, 'min_age': age})
    except FileNotFoundError:
        print("Movie file not found")
    return movies

def save_name(filename, name, age):
    """Save new name and age to database"""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f"{name};{age}\n")

def recommend_movies(age, movies):
    """Recommend movies based on user age"""
    recommended = [m for m in movies if m['min_age'] <= age]
    return recommended

def save_movies(filename, movies):
    """Save all movies to file"""
    with open(filename, 'w', encoding='utf-8') as f:
        for movie in movies:
            f.write(f"{movie['title']};{movie['min_age']}\n")

def add_movie(filename, title, min_age):
    """Add a new movie to the database"""
    movies = load_movies(filename)
    movies.append({'title': title, 'min_age': min_age})
    save_movies(filename, movies)

def main():
    """Main function to run the movie recommendation system."""
    print("=" * 50)
    print("Welcome to the movie recommendation system!")
    print("=" * 50)

    name = input("\nEnter your name: ").strip()
    existing_names = load_names('names.txt')

    if name == "admin":
        while True:
            print("\nAdmin menu:")
            print("1) Add movie")
            print("2) Remove movie")
            print("3) Print all movies")
            print("0) Exit")

            choice = input("Choose an option (0-3): ").strip()

            if choice == '1':
                title = input("Enter movie title: ").strip()
                min_age = int(input("Enter minimum age: "))
                add_movie('movies.txt', title, min_age)
                print("Movie added successfully!")
            elif choice == '2':
                movies = load_movies('movies.txt')
                if not movies:
                    print("No movies to remove.")
                else:
                    print("Available movies:")
                    for i, movie in enumerate(movies):
                        print(f"{i+1}. {movie['title']} (min age: {movie['min_age']})")
                    try:
                        idx = int(input("Enter the number of the movie to remove: ")) - 1
                        if 0 <= idx < len(movies):
                            removed = movies.pop(idx)
                            save_movies('movies.txt', movies)
                            print(f"Removed: {removed['title']}")
                        else:
                            print("Invalid choice.")
                    except ValueError:
                        print("Invalid input.")
            elif choice == '3':
                movies = load_movies('movies.txt')
                if not movies:
                    print("No movies in the database.")
                else:
                    print("All movies:")
                    for movie in movies:
                        print(f"- {movie['title']} (min age: {movie['min_age']})")
            elif choice == '0':
                print("Admin session ended.")
                break
            else:
                print("Invalid option. Please choose 0-3.")
    else:
        if name in existing_names:
            user_age = existing_names[name]
            print(f"\nWelcome back, {name}! You are {user_age} years old.")
        else:
            print(f"\nUser not found: {name}")
            create = input("Do you want to create a user with this name? (y/n): ").strip().lower()
            if create != 'y':
                print("Goodbye!")
                return

            user_age = int(input("Enter your age: "))
            save_name('names.txt', name, user_age)

        # Load and recommend movies
        movies = load_movies('movies.txt')
        recommended = recommend_movies(user_age, movies)

        if recommended:
            print(f"\n🎬 Recommended movies for you ({user_age} years old):")
            print("-" * 50)
            for movie in recommended:
                print(f"  ✓ {movie['title']} (from {movie['min_age']} years old)")
        else:
            print("\nNo movies recommended for your age.")

if __name__ == "__main__":
    main()
