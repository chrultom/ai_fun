import tkinter as tk
from tkinter import messagebox, simpledialog

# Funkcje logiki (skopiowane z main.py)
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
        messagebox.showerror("Error", "Movie file not found")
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


class MovieApp:
    def __init__(self, main_window):
        self.root = main_window
        self.root.title("Movie Recommendation System")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")
        
        self.current_user = None
        self.current_age = None
        self.is_admin = False
        
        self.show_login_screen()
    
    def clear_window(self):
        """Clear all widgets from window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    # ===== LOGIN SCREEN =====
    def show_login_screen(self):
        """Show login screen with username input"""
        self.clear_window()
        self.is_admin = False
        self.current_user = None
        self.current_age = None
        
        # Title
        title = tk.Label(self.root, text="🎬 Movie Recommendation System", 
                        font=("Arial", 20, "bold"), bg="#f0f0f0")
        title.pack(pady=30)
        
        # Input frame
        frame = tk.Frame(self.root, bg="#f0f0f0")
        frame.pack(padx=20, pady=20)
        
        label = tk.Label(frame, text="Enter your username:", 
                        font=("Arial", 12), bg="#f0f0f0")
        label.pack(pady=10)
        
        self.username_entry = tk.Entry(frame, font=("Arial", 12), width=30)
        self.username_entry.pack(pady=10)
        self.username_entry.focus()
        
        # Login button
        login_btn = tk.Button(frame, text="Login", 
                             command=self.handle_login,
                             font=("Arial", 12, "bold"),
                             bg="#4CAF50", fg="white",
                             padx=20, pady=10,
                             cursor="hand2")
        login_btn.pack(pady=20)
        
        # Bind Enter key
        self.username_entry.bind('<Return>', lambda e: self.handle_login())
    
    def handle_login(self):
        """Handle login button click"""
        username = self.username_entry.get().strip()
        
        if not username:
            messagebox.showwarning("Warning", "Please enter a username")
            return
        
        self.current_user = username
        
        if username == "admin":
            self.is_admin = True
            self.show_admin_menu()
        else:
            self.handle_user_login()
    
    # ===== USER LOGIN =====
    def handle_user_login(self):
        """Handle regular user login"""
        existing_names = load_names('names.txt')
        
        if self.current_user in existing_names:
            self.current_age = existing_names[self.current_user]
            self.show_recommendations()
        else:
            # Ask to create user
            result = messagebox.askyesno(
                "User Not Found",
                f"User '{self.current_user}' not found.\nDo you want to create an account?"
            )
            
            if result:
                self.show_age_creation_dialog()
            else:
                self.show_login_screen()
    
    def show_age_creation_dialog(self):
        """Show dialog to enter age for new user"""
        while True:
            try:
                age_str = simpledialog.askstring(
                    "Create Account",
                    "Enter your age:"
                )
                
                if age_str is None:  # Cancel button
                    self.show_login_screen()
                    return
                
                age = int(age_str)
                if age < 0 or age > 120:
                    messagebox.showerror("Error", "Please enter a valid age (0-120)")
                    continue
                
                self.current_age = age
                save_name('names.txt', self.current_user, age)
                messagebox.showinfo("Success", f"Account created! Welcome, {self.current_user}!")
                self.show_recommendations()
                return
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
    
    # ===== RECOMMENDATIONS SCREEN =====
    def show_recommendations(self):
        """Show movie recommendations for user"""
        self.clear_window()
        
        # Header
        header = tk.Label(self.root, 
                         text=f"Welcome, {self.current_user}! (Age: {self.current_age})",
                         font=("Arial", 16, "bold"), bg="#f0f0f0")
        header.pack(pady=20)
        
        # Get recommendations
        movies = load_movies('movies.txt')
        recommended = recommend_movies(self.current_age, movies)
        
        # Content frame
        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        if recommended:
            title = tk.Label(content_frame, 
                           text=f"🎬 Recommended movies for you ({len(recommended)} found):",
                           font=("Arial", 12, "bold"), bg="#f0f0f0")
            title.pack(anchor=tk.W, pady=10)
            
            # Listbox with scrollbar
            list_frame = tk.Frame(content_frame, bg="white", relief=tk.SUNKEN, bd=1)
            list_frame.pack(fill=tk.BOTH, expand=True)
            
            scrollbar = tk.Scrollbar(list_frame)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            movie_listbox = tk.Listbox(list_frame, 
                                      font=("Arial", 11),
                                      yscrollcommand=scrollbar.set,
                                      height=12)
            movie_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.config(command=movie_listbox.yview)
            
            for movie in recommended:
                movie_listbox.insert(tk.END, 
                    f"✓ {movie['title']} (min age: {movie['min_age']})")
        else:
            message = tk.Label(content_frame,
                             text="No movies available for your age yet.",
                             font=("Arial", 12), fg="gray", bg="#f0f0f0")
            message.pack(pady=30)
        
        # Logout button
        logout_btn = tk.Button(self.root, text="Logout",
                              command=self.show_login_screen,
                              font=("Arial", 10),
                              bg="#f44336", fg="white",
                              padx=20, pady=10,
                              cursor="hand2")
        logout_btn.pack(pady=20)
    
    # ===== ADMIN MENU =====
    def show_admin_menu(self):
        """Show admin menu"""
        self.clear_window()
        
        title = tk.Label(self.root, text="Admin Menu",
                        font=("Arial", 18, "bold"), bg="#f0f0f0")
        title.pack(pady=30)
        
        buttons_frame = tk.Frame(self.root, bg="#f0f0f0")
        buttons_frame.pack(padx=20, pady=20)
        
        # Buttons
        btn_add = tk.Button(buttons_frame, text="➕ Add Movie",
                           command=self.admin_add_movie,
                           font=("Arial", 12, "bold"),
                           bg="#2196F3", fg="white",
                           width=20, height=2, cursor="hand2")
        btn_add.pack(pady=10, fill=tk.X)
        
        btn_remove = tk.Button(buttons_frame, text="➖ Remove Movie",
                              command=self.admin_remove_movie,
                              font=("Arial", 12, "bold"),
                              bg="#FF9800", fg="white",
                              width=20, height=2, cursor="hand2")
        btn_remove.pack(pady=10, fill=tk.X)
        
        btn_list = tk.Button(buttons_frame, text="📋 List All Movies",
                            command=self.admin_list_movies,
                            font=("Arial", 12, "bold"),
                            bg="#4CAF50", fg="white",
                            width=20, height=2, cursor="hand2")
        btn_list.pack(pady=10, fill=tk.X)
        
        btn_logout = tk.Button(buttons_frame, text="🚪 Logout",
                              command=self.show_login_screen,
                              font=("Arial", 12, "bold"),
                              bg="#f44336", fg="white",
                              width=20, height=2, cursor="hand2")
        btn_logout.pack(pady=10, fill=tk.X)
    
    def admin_add_movie(self):
        """Add a new movie (admin)"""
        # Get title
        title = simpledialog.askstring("Add Movie", "Enter movie title:")
        if title is None:
            return
        
        if not title.strip():
            messagebox.showerror("Error", "Title cannot be empty")
            return
        
        # Get age
        while True:
            try:
                age_str = simpledialog.askstring("Add Movie", "Enter minimum age:")
                if age_str is None:
                    return
                
                age = int(age_str)
                if age < 0 or age > 120:
                    messagebox.showerror("Error", "Please enter a valid age (0-120)")
                    continue
                
                add_movie('movies.txt', title.strip(), age)
                messagebox.showinfo("Success", f"Movie '{title}' added successfully!")
                self.show_admin_menu()
                return
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
    
    def admin_remove_movie(self):
        """Remove a movie (admin)"""
        movies = load_movies('movies.txt')
        
        if not movies:
            messagebox.showinfo("Info", "No movies to remove.")
            self.show_admin_menu()
            return
        
        # Create selection dialog
        top = tk.Toplevel(self.root)
        top.title("Remove Movie")
        top.geometry("400x400")
        top.configure(bg="#f0f0f0")
        
        label = tk.Label(top, text="Select a movie to remove:",
                        font=("Arial", 12, "bold"), bg="#f0f0f0")
        label.pack(pady=10)
        
        # Listbox with scrollbar
        list_frame = tk.Frame(top, bg="white", relief=tk.SUNKEN, bd=1)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        movie_listbox = tk.Listbox(list_frame, 
                                  font=("Arial", 10),
                                  yscrollcommand=scrollbar.set,
                                  height=12)
        movie_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=movie_listbox.yview)
        
        for i, movie in enumerate(movies):
            movie_listbox.insert(tk.END, 
                f"{i+1}. {movie['title']} (min age: {movie['min_age']})")
        
        def remove_selected():
            selection = movie_listbox.curselection()
            if not selection:
                messagebox.showwarning("Warning", "Please select a movie")
                return
            
            idx = selection[0]
            removed = movies.pop(idx)
            save_movies('movies.txt', movies)
            messagebox.showinfo("Success", f"Removed: {removed['title']}")
            top.destroy()
            self.show_admin_menu()
        
        btn_remove = tk.Button(top, text="Remove Selected",
                              command=remove_selected,
                              font=("Arial", 10, "bold"),
                              bg="#f44336", fg="white",
                              cursor="hand2")
        btn_remove.pack(pady=10)
    
    def admin_list_movies(self):
        """List all movies (admin)"""
        movies = load_movies('movies.txt')
        
        # Create window
        top = tk.Toplevel(self.root)
        top.title("All Movies")
        top.geometry("400x400")
        top.configure(bg="#f0f0f0")
        
        label = tk.Label(top, text="All Movies in Database:",
                        font=("Arial", 12, "bold"), bg="#f0f0f0")
        label.pack(pady=10)
        
        if not movies:
            empty_label = tk.Label(top, text="No movies in database.",
                                 font=("Arial", 11), fg="gray", bg="#f0f0f0")
            empty_label.pack(pady=20)
        else:
            # Listbox with scrollbar
            list_frame = tk.Frame(top, bg="white", relief=tk.SUNKEN, bd=1)
            list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            scrollbar = tk.Scrollbar(list_frame)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            movie_listbox = tk.Listbox(list_frame,
                                      font=("Arial", 10),
                                      yscrollcommand=scrollbar.set,
                                      height=15)
            movie_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.config(command=movie_listbox.yview)
            
            for movie in movies:
                movie_listbox.insert(tk.END,
                    f"• {movie['title']} (min age: {movie['min_age']})")
        
        close_btn = tk.Button(top, text="Close",
                             command=top.destroy,
                             font=("Arial", 10),
                             bg="#4CAF50", fg="white",
                             cursor="hand2")
        close_btn.pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = MovieApp(root)
    root.mainloop()
