import io
import os
import tempfile
import unittest
from unittest.mock import patch
from main import load_names, load_movies, save_name, recommend_movies, save_movies, add_movie, main

class TestMainFunctions(unittest.TestCase):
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

    def test_load_movies(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.write('Toy Story;3\nInception;13\nBadLine\n')
            tf.close()
            movies = load_movies(tf.name)
            self.assertIsInstance(movies, list)
            titles = [m['title'] for m in movies]
            self.assertIn('Toy Story', titles)
            self.assertIn('Inception', titles)
            ages = {m['title']: m['min_age'] for m in movies}
            self.assertEqual(ages['Toy Story'], 3)
            self.assertEqual(ages['Inception'], 13)
        finally:
            os.unlink(tf.name)

    def test_save_name_appends(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.close()
            save_name(tf.name, 'NewUser', 40)
            with open(tf.name, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertIn('NewUser;40', content)
        finally:
            os.unlink(tf.name)

    def test_recommend_movies_filters(self):
        movies = [
            {'title': 'A', 'min_age': 3},
            {'title': 'B', 'min_age': 12},
            {'title': 'C', 'min_age': 16},
        ]
        rec_for_10 = recommend_movies(10, movies)
        titles = [m['title'] for m in rec_for_10]
        self.assertIn('A', titles)
        self.assertNotIn('B', titles)
        self.assertNotIn('C', titles)

    def test_save_movies(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.close()
            movies = [
                {'title': 'Toy Story', 'min_age': 3},
                {'title': 'Inception', 'min_age': 13}
            ]
            save_movies(tf.name, movies)
            with open(tf.name, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertIn('Toy Story;3', content)
            self.assertIn('Inception;13', content)
        finally:
            os.unlink(tf.name)

    def test_add_movie(self):
        tf = tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8')
        try:
            tf.write('Existing Movie;10\n')
            tf.close()
            add_movie(tf.name, 'New Movie', 15)
            movies = load_movies(tf.name)
            titles = [m['title'] for m in movies]
            self.assertIn('Existing Movie', titles)
            self.assertIn('New Movie', titles)
            ages = {m['title']: m['min_age'] for m in movies}
            self.assertEqual(ages['Existing Movie'], 10)
            self.assertEqual(ages['New Movie'], 15)
        finally:
            os.unlink(tf.name)

    def test_main_exits_when_user_not_created(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                # create empty data files
                open('names.txt', 'w', encoding='utf-8').close()
                open('movies.txt', 'w', encoding='utf-8').close()

                inputs = ['UnknownUser', 'n']
                with patch('builtins.input', side_effect=inputs), patch('sys.stdout', new=io.StringIO()) as fake_out:
                    main()
                output = fake_out.getvalue()
                self.assertIn('User not found', output)
                self.assertIn('Goodbye', output)

                with open('names.txt', 'r', encoding='utf-8') as f:
                    self.assertNotIn('UnknownUser', f.read())
            finally:
                os.chdir(cwd)

    def test_main_creates_user_when_confirmed(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                # prepare movie data so recommendation runs
                with open('movies.txt', 'w', encoding='utf-8') as f:
                    f.write('Toy Story;3\n')

                inputs = ['NewUser', 'y', '25']
                with patch('builtins.input', side_effect=inputs), patch('sys.stdout', new=io.StringIO()) as fake_out:
                    main()
                output = fake_out.getvalue()
                self.assertIn('Recommended movies', output)

                with open('names.txt', 'r', encoding='utf-8') as f:
                    self.assertIn('NewUser;25', f.read())
            finally:
                os.chdir(cwd)
