import os
import sys
import tempfile
import unittest
import tkinter as tk

# Check if we're in GitHub Actions (has Xvfb available)
IS_GITHUB_ACTIONS = os.environ.get('GITHUB_ACTIONS') == 'true'

# Check if tkinter display is available (for local testing)
try:
    _test_root = tk.Tk()
    _test_root.destroy()
    HAS_DISPLAY = True
except tk.TclError:
    # On Windows in venv, display might not initialize properly
    # But GitHub Actions with Xvfb should work
    HAS_DISPLAY = IS_GITHUB_ACTIONS

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gui_main import load_names, load_movies, save_name, recommend_movies, save_movies, add_movie, MovieApp


class TestGUIFunctions(unittest.TestCase):
    """Test the logic functions used in GUI (same as console version)"""
    
    def test_load_names_with_ages(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.write('Anna;28\nTomasz;35\n')
            tf.close()
            result = load_names(tf.name)
            self.assertIsInstance(result, dict)
            self.assertEqual(result.get('Anna'), 28)
            self.assertEqual(result.get('Tomasz'), 35)
        finally:
            os.unlink(tf.name)

    def test_load_names_empty_file(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.close()
            result = load_names(tf.name)
            self.assertIsInstance(result, dict)
            self.assertEqual(len(result), 0)
        finally:
            os.unlink(tf.name)

    def test_load_movies(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.write('Toy Story;3\nInception;13\n')
            tf.close()
            movies = load_movies(tf.name)
            self.assertIsInstance(movies, list)
            self.assertEqual(len(movies), 2)
            titles = [m['title'] for m in movies]
            self.assertIn('Toy Story', titles)
            self.assertIn('Inception', titles)
        finally:
            os.unlink(tf.name)

    def test_save_name_appends(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.close()
            save_name(tf.name, 'NewUser', 25)
            with open(tf.name, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertIn('NewUser;25', content)
        finally:
            os.unlink(tf.name)

    def test_recommend_movies_filters(self):
        movies = [
            {'title': 'Movie A', 'min_age': 3},
            {'title': 'Movie B', 'min_age': 12},
            {'title': 'Movie C', 'min_age': 16},
        ]
        
        # Test for age 10
        rec_10 = recommend_movies(10, movies)
        titles_10 = [m['title'] for m in rec_10]
        self.assertIn('Movie A', titles_10)
        self.assertNotIn('Movie B', titles_10)
        
        # Test for age 15
        rec_15 = recommend_movies(15, movies)
        titles_15 = [m['title'] for m in rec_15]
        self.assertIn('Movie A', titles_15)
        self.assertIn('Movie B', titles_15)
        self.assertNotIn('Movie C', titles_15)
        
        # Test for age 20
        rec_20 = recommend_movies(20, movies)
        self.assertEqual(len(rec_20), 3)

    def test_save_movies_creates_file(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.close()
            movies = [
                {'title': 'Toy Story', 'min_age': 3},
                {'title': 'Inception', 'min_age': 13}
            ]
            save_movies(tf.name, movies)
            loaded = load_movies(tf.name)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]['title'], 'Toy Story')
        finally:
            os.unlink(tf.name)

    def test_add_movie_appends(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.write('Existing;10\n')
            tf.close()
            add_movie(tf.name, 'New Movie', 15)
            movies = load_movies(tf.name)
            titles = [m['title'] for m in movies]
            self.assertIn('Existing', titles)
            self.assertIn('New Movie', titles)
            self.assertEqual(len(movies), 2)
        finally:
            os.unlink(tf.name)


@unittest.skipIf(not HAS_DISPLAY, "Skipping GUI tests - tkinter display not available")
class TestMovieAppClass(unittest.TestCase):
    """Test MovieApp GUI class methods"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.root = tk.Tk()
        self.app = MovieApp(self.root)
    
    def tearDown(self):
        """Clean up after tests"""
        self.root.destroy()
    
    def test_app_initialization(self):
        """Test that app initializes with correct state"""
        self.assertIsNone(self.app.current_user)
        self.assertIsNone(self.app.current_age)
        self.assertFalse(self.app.is_admin)
    
    def test_clear_window(self):
        """Test that clear_window removes widgets"""
        # Add some widgets
        tk.Label(self.root, text="Test").pack()
        self.assertGreater(len(self.root.winfo_children()), 0)
        
        # Clear window
        self.app.clear_window()
        self.assertEqual(len(self.root.winfo_children()), 0)
    
    def test_recommend_movies_empty(self):
        """Test recommendation with empty movie list"""
        recommended = recommend_movies(25, [])
        self.assertEqual(len(recommended), 0)
    
    def test_recommend_movies_exact_age(self):
        """Test recommendation with exact age match"""
        movies = [{'title': 'Test', 'min_age': 15}]
        recommended = recommend_movies(15, movies)
        self.assertEqual(len(recommended), 1)
        self.assertEqual(recommended[0]['title'], 'Test')
        
        # User slightly younger should not get it
        recommended_young = recommend_movies(14, movies)
        self.assertEqual(len(recommended_young), 0)


class TestDataPersistence(unittest.TestCase):
    """Test that data is correctly saved and loaded"""
    
    def test_roundtrip_names(self):
        """Test saving and loading names maintains data integrity"""
        with tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8') as tf:
            fname = tf.name
        
        try:
            # Save some names
            save_name(fname, 'Alice', 20)
            save_name(fname, 'Bob', 25)
            save_name(fname, 'Charlie', 30)
            
            # Load and verify
            loaded = load_names(fname)
            self.assertEqual(loaded['Alice'], 20)
            self.assertEqual(loaded['Bob'], 25)
            self.assertEqual(loaded['Charlie'], 30)
        finally:
            os.unlink(fname)
    
    def test_roundtrip_movies(self):
        """Test saving and loading movies maintains data integrity"""
        with tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8') as tf:
            fname = tf.name
        
        try:
            movies = [
                {'title': 'Action Movie', 'min_age': 13},
                {'title': 'Kids Movie', 'min_age': 0},
                {'title': 'Adult Movie', 'min_age': 18},
            ]
            
            # Save
            save_movies(fname, movies)
            
            # Load and verify
            loaded = load_movies(fname)
            self.assertEqual(len(loaded), 3)
            self.assertEqual(loaded[0]['title'], 'Action Movie')
            self.assertEqual(loaded[1]['min_age'], 0)
            self.assertEqual(loaded[2]['title'], 'Adult Movie')
        finally:
            os.unlink(fname)


if __name__ == '__main__':
    unittest.main()
