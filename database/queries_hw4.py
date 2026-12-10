table_movies = """
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        genre TEXT,
        film_id INTEGER NOT NULL
    )
"""

insert_movie = "INSERT INTO movies (name, genre, film_id) VALUES (?, ?, ?)"

table_reviews = """
    CREATE TABLE IF NOT EXISTS movie_reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        rating INTEGER,
        review TEXT,
        film_id INTEGER NOT NULL
    )
"""

insert_review = "INSERT INTO movie_reviews (rating, review, film_id) VALUES (?, ?, ?)"

select_movies = """
SELECT name, genre, rating, review, m.film_id
FROM movies m
INNER JOIN movie_reviews mr ON m.film_id = mr.film_id;
"""