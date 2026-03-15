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

def add_movie(filename, title, min_age):
    """Add a new movie to the database"""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f"{title};{min_age}\n")

def main():
    """Main function to run the movie recommendation system."""
    print("=" * 50)
    print("Welcome to the movie recommendation system!")
    print("=" * 50)

    name = input("\nEnter your name: ").strip()
    existing_names = load_names('names.txt')

    if name == "admin":
        add_choice = input("Do you want to add a movie? (y/n): ").strip().lower()
        if add_choice == 'y':
            title = input("Enter movie title: ").strip()
            min_age = int(input("Enter minimum age: "))
            add_movie('movies.txt', title, min_age)
            print("Movie added successfully!")
        print("Admin session ended.")
    else:
        if name in existing_names:
            user_age = existing_names[name]
            print(f"\nWelcome back, {name}! You are {user_age} years old.")
        else:
            print(f"\nNew user: {name}")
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
