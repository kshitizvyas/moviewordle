import random
import re
import unicodedata
import csv
from typing import Optional, Dict, List, Set
# --------------------------
# Data Models
# --------------------------

DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]
MAX_GUESSES = 6

class Movie:
    """Represents a movie with all its metadata"""
    
    def __init__(self, title: str, difficulty: str, year: str, quote: str, 
                 genre: str, director: str, stars: str):
        self.title = title
        self.difficulty = difficulty.capitalize()
        self.year = year
        self.quote = quote
        self.genre = genre
        self.director = director
        self.stars = stars
        self.key = self._normalize(title)
    
    @staticmethod
    def _normalize(title: str) -> str:
        """Normalize movie title for comparison"""
        title = unicodedata.normalize("NFKD", title)
        title = "".join(c for c in title if not unicodedata.combining(c))
        return re.sub(r"[^A-Za-z0-9]", "", title).lower()


class MovieDataManager:
    """Manages movie data loading and querying"""
    
    def __init__(self, movies_csv: str, guesses_csv: str):
        self.movies: List[Movie] = []
        self.difficulty_buckets: Dict[str, List[Movie]] = {d: [] for d in DIFFICULTY_LEVELS}
        self.allowed_guesses: Set[str] = set()
        self.metadata = {}
        
        self._load_data(movies_csv, guesses_csv)
    
    def _load_data(self, movies_csv: str, guesses_csv: str):
        """Load all data from CSV files"""
        self._load_movies(movies_csv)
        self._load_allowed_guesses(guesses_csv)
        self._organize_movies()
    
    def _load_movies(self, csv_path: str):
        """Load movie data from CSV"""
        with open(csv_path, encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                movie = Movie(
                    title=row["title"].strip(),
                    difficulty=row["difficulty"].strip(),
                    year=row["year"].strip(),
                    quote=row["quote"].strip(),
                    genre=row["genre"].strip(),
                    director=row["director"].strip(),
                    stars=row["stars"].strip()
                )
                self.movies.append(movie)
    
    def _load_allowed_guesses(self, csv_path: str):
        """Load allowed guess titles from CSV"""
        with open(csv_path, encoding='utf-8') as f:
            for line in f:
                for title in line.strip().split():
                    normalized = Movie._normalize(title)
                    if normalized:
                        self.allowed_guesses.add(normalized)
    
    def _organize_movies(self):
        """Organize movies by difficulty and build metadata index"""
        for movie in self.movies:
            if movie.difficulty in self.difficulty_buckets:
                self.difficulty_buckets[movie.difficulty].append(movie)
            self.metadata[movie.key] = movie
    
    def get_random_movie(self, difficulty: str) -> Optional[Movie]:
        """Get random movie from specified difficulty"""
        pool = self.difficulty_buckets.get(difficulty, [])
        return random.choice(pool) if pool else None
    
    def is_valid_guess(self, guess: str) -> bool:
        """Check if guess is valid"""
        normalized = Movie._normalize(guess)
        return normalized in self.allowed_guesses or normalized in self.metadata
    
    def get_movie(self, normalized_key: str) -> Optional[Movie]:
        """Get movie by normalized key"""
        return self.metadata.get(normalized_key)