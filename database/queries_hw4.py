table_movies = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT NOT NULL,
    rating INTEGER NOT NULL
)
"""

insert_movie = """INSERT INTO movies (name, genre, rating)VALUES (?, ?, ?)"""