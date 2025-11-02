from game_data import Movie
import game_data as gd

# --------------------------
# Game Start Logic
# --------------------------

class GameState:
    """Manages the state of a single game"""
    
    def __init__(self, movie: Movie):
        self.movie = movie
        self.guesses_made = 0
        self.max_guesses = gd.MAX_GUESSES
        self.active = True
        self.won = False
    
    def make_guess(self, guess: str) -> bool:
        """Process a guess and return True if correct"""
        self.guesses_made += 1
        normalized = Movie._normalize(guess)
        is_correct = normalized == self.movie.key
        
        if is_correct:
            self.won = True
            self.active = False
        elif self.guesses_made >= self.max_guesses:
            self.active = False
        
        return is_correct
    
    @property
    def guesses_remaining(self) -> int:
        """Get number of guesses remaining"""
        return self.max_guesses - self.guesses_made