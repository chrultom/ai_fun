# Movie Recommendation System

[![Python CI](https://github.com/chrultom/ai_fun/actions/workflows/python-ci.yml/badge.svg)](https://github.com/chrultom/ai_fun/actions/workflows/python-ci.yml)

A simple Python-based movie recommendation system that suggests movies based on user age. Users can enter their name and age, and the system will recommend appropriate movies from a database. Admins can manage the movie database by adding or removing movies.

## Features

- **User Registration/Login**: Users enter their name and age. New users are saved to a file.
- **Movie Recommendations**: Based on the user's age, the system recommends movies that are suitable (minimum age <= user age).
- **Admin Mode**: When logging in as "admin", you get a numbered menu (1=add movie, 2=remove movie, 3=list movies, 0=exit) to manage the database.
- **User Creation Prompt**: If you enter a name that doesn't exist, the system asks if you want to create a user record; if you decline, the program exits.
- **Data Storage**: Movies and user data are stored in simple text files (`movies.txt` and `names.txt`).

## Project Structure

- `main.py`: Console-based entry point with all functions.
- `gui_main.py`: GUI version using tkinter (modern, user-friendly interface).
- `movies.txt`: Text file storing movie data in the format `title;min_age`.
- `names.txt`: Text file storing user data in the format `name;age`.
- `venv/`: Virtual environment directory (Python dependencies isolation).
- `tests/`: Directory with unit tests.
  - `test_main.py`: Unit tests for key functions.

## How to Run

### Option 1: GUI Version (Recommended) 🖥️

The GUI version provides a user-friendly graphical interface.

1. Ensure you have Python 3 installed.
2. Clone or download the project.
3. Create and activate a virtual environment:
   ```
   python -m venv venv
   .\venv\Scripts\activate
   ```
4. Run the GUI application:
   ```
   python gui_main.py
   ```

### Option 2: Console Version 💻

The original console-based version.

1. Ensure you have Python 3 installed.
2. Clone or download the project.
3. Run the main script:
   ```
   python main.py
   ```

## Usage

### GUI Version Features 🎨
- **Login Screen**: Simple username input with Enter key support
- **User Dashboard**: View all recommended movies for your age
- **Admin Panel**: Full movie database management (add, remove, list)
- **Interactive Dialogs**: Modal windows for data entry and selection
- **Responsive UI**: Clean, modern interface with color-coded buttons

### For Regular Users (Console)
- Enter your name when prompted.
- If you're a new user, enter your age.
- The system will display recommended movies based on your age.

### For Admins (Console)
- Log in with the name "admin".
- Choose to add a movie: Enter the title and minimum age.
- Choose to remove a movie: Select from the list of available movies.
- Choose to list all movies: Displays all movies in the database.
- The changes are saved to `movies.txt`.

## Running Tests

To run the unit tests, use:
```
python -m pytest tests/
```

## Example

Sample `movies.txt`:
```
Toy Story;3
Inception;13
The Dark Knight;12
```

Sample `names.txt`:
```
Anna;28
Tomasz;35
```

## Notes

- No external libraries are required; uses only standard Python modules.
- Data is stored in plain text files for simplicity.
- This is a mini project for demonstration purposes. **Pure vibe coding** – not a single line was written manually.