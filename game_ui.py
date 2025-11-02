import customtkinter as ctk
from game_data import Movie  
from game_state import GameState
from typing import Optional
import game_data as gd
# --------------------------
# UI Components
# --------------------------

INSTRUCTIONS = """Format Examples:
• The Godfather Part II → 'thegodfather2' or 'the god father 2'
• Captain America: Civil War → 'captain america civil war'
• Terminator 2: Judgement Day → 'Terminator2'"""

class HintPanel:
    """Manages hint display"""
    
    def __init__(self, parent, row_start: int):
        self.labels = {}
        self._create_labels(parent, row_start)
    
    def _create_labels(self, parent, row_start: int):
        """Create hint labels"""
        hints = [
            ("quote", 0, 18, "bold"),
            ("letters", 1, 16, "normal"),
            ("year", 2, 16, "normal"),
            ("genre", 3, 16, "normal"),
            ("director", 4, 16, "normal"),
            ("stars", 5, 16, "normal")
        ]
        
        for name, offset, size, weight in hints:
            label = ctk.CTkLabel(
                parent,
                text="",
                wraplength=700,
                justify="center",
                font=("Helvetica", size, weight)
            )
            label.grid(row=row_start + offset, column=0, padx=12, pady=(4, 2), sticky="ew")
            self.labels[name] = label
    
    def reset(self):
        """Clear all hints"""
        for label in self.labels.values():
            label.configure(text="")
    
    def show_initial_hints(self, movie: Movie):
        """Show quote and letter count"""
        self.labels["quote"].configure(text=f'Quote: "{movie.quote}"')
        self.labels["letters"].configure(text=f"💡 Number of letters: {len(movie.key)}")
    
    def update(self, game_state: GameState):
        """Update hints based on game progress"""
        movie = game_state.movie
        
        if game_state.guesses_made == 2:
            self.labels["year"].configure(text=f"💡 Year: {movie.year}")
        if game_state.guesses_made == 3:
            self.labels["genre"].configure(text=f"💡 Genre: {movie.genre}")
        if game_state.guesses_made == 4:
            self.labels["director"].configure(text=f"💡 Director: {movie.director}")
        if game_state.guesses_made == 5:
            self.labels["stars"].configure(text=f"💡 Stars: {movie.stars}")

# --------------------------
# Main Application UI
# --------------------------

class MovieWordleGameUI(ctk.CTk):
    """Main application window"""
    
    def __init__(self, data_manager):
        super().__init__()
        self.data_manager = data_manager
        self.game_state: Optional[GameState] = None
        
        self._setup_window()
        self._setup_layout()
        self._create_widgets()
    
    def _setup_window(self):
        """Configure main window"""
        self.title("Movie Wordle")
        self.geometry("980x680")
        self.minsize(900, 620)
        self.state('zoomed')
        self.resizable(width=False, height=False)
    
    def _setup_layout(self):
        """Configure grid layout"""
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=0)
        self.rowconfigure(0, weight=1)
    
    def _create_widgets(self):
        """Create all UI widgets"""
        self._create_left_panel()
        self._create_center_panel()
        self._create_right_panel()
    
    def _create_left_panel(self):
        """Create settings panel"""
        left = ctk.CTkFrame(self, corner_radius=12)
        left.grid(row=0, column=0, sticky="nsw", padx=12, pady=12)
        
        ctk.CTkLabel(left, text="Settings", font=("Helvetica", 20, "bold")).pack(padx=12, pady=(12, 6))
        
        ctk.CTkLabel(left, text="Difficulty").pack(padx=12, pady=(8, 2))
        self.difficulty_var = ctk.StringVar(value="Easy")
        self.diff_menu = ctk.CTkOptionMenu(left, values=gd.DIFFICULTY_LEVELS, variable=self.difficulty_var)
        self.diff_menu.pack(padx=12, pady=4, fill="x")
        
        self.new_btn = ctk.CTkButton(left, text="New Game", command=self._new_game)
        self.new_btn.pack(padx=12, pady=(16, 8), fill="x")
        
        self.give_up_btn = ctk.CTkButton(left, text="Give Up", command=self._give_up, state="disabled")
        self.give_up_btn.pack(padx=12, pady=(4, 8), fill="x")
        
        self.guesses_label = ctk.CTkLabel(left, text="Guesses left: 0")
        self.guesses_label.pack(padx=12, pady=(10, 6))
    
    def _create_center_panel(self):
        """Create main game panel"""
        center = ctk.CTkFrame(self, corner_radius=12)
        center.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)
        
        # Configure rows
        for i in range(6):
            center.rowconfigure(i, weight=0)
        center.rowconfigure(6, weight=1)  # Guess history
        center.rowconfigure(7, weight=0)  # Entry
        center.columnconfigure(0, weight=1)
        
        # Hint panel
        self.hint_panel = HintPanel(center, row_start=0)
        self.hint_panel.labels["quote"].configure(text="Click 'New Game' to start!")
        
        # Guess history
        self.guess_history = ctk.CTkTextbox(
            center,
            wrap="word",
            font=("Helvetica", 20, "bold"),
            border_width=0,
            corner_radius=0,
            fg_color="transparent"
        )
        self.guess_history.grid(row=6, column=0, padx=12, pady=(10, 10), sticky="nsew")
        self.guess_history.configure(state="disabled")
        
        # Entry row
        entry_frame = ctk.CTkFrame(center)
        entry_frame.grid(row=7, column=0, padx=12, pady=(8, 14), sticky="ew")
        entry_frame.columnconfigure(0, weight=1)
        
        self.guess_entry = ctk.CTkEntry(
            entry_frame,
            placeholder_text="Type your guess and press Enter",
            font=("Helvetica", 14),
            state="disabled"
        )
        self.guess_entry.grid(row=0, column=0, padx=(0, 8), pady=4, sticky="ew")
        self.guess_entry.bind("<Return>", lambda e: self._on_guess())
        
        self.guess_btn = ctk.CTkButton(
            entry_frame,
            text="Guess",
            command=self._on_guess,
            state="disabled",
            font=("Helvetica", 14)
        )
        self.guess_btn.grid(row=0, column=1, padx=(8, 0), pady=4, sticky="e")
    
    def _create_right_panel(self):
        """Create info panel"""
        right = ctk.CTkFrame(self, corner_radius=12, width=260)
        right.grid(row=0, column=2, sticky="nse", padx=12, pady=12)
        right.grid_propagate(False)
        right.columnconfigure(0, weight=1)
        
        ctk.CTkLabel(right, text="Movie Info", font=("Helvetica", 20, "bold")).grid(
            row=0, column=0, padx=12, pady=(12, 6), sticky="n"
        )
        
        self.title_label = ctk.CTkLabel(right, text="Title: —", wraplength=240, justify="left")
        self.title_label.grid(row=1, column=0, padx=12, pady=4, sticky="w")
        
        self.status_label = ctk.CTkLabel(
            right, text="", wraplength=240, justify="left", text_color=("gray20", "gray70")
        )
        self.status_label.grid(row=2, column=0, padx=12, pady=(12, 8), sticky="w")
        
        self.instructions_label = ctk.CTkLabel(
            right, text=INSTRUCTIONS, wraplength=240, justify="left", text_color=("gray20", "gray70")
        )
        self.instructions_label.grid(row=3, column=0, padx=12, pady=(12, 8), sticky="w")
    
    def _new_game(self):
        """Start a new game"""
        difficulty = self.difficulty_var.get()
        movie = self.data_manager.get_random_movie(difficulty)
        
        if not movie:
            self.status_label.configure(text=f"No movies available for {difficulty}.")
            return
        
        self.game_state = GameState(movie)
        
        # Reset UI
        self.hint_panel.reset()
        self.hint_panel.show_initial_hints(movie)
        self.title_label.configure(text="Title: —")
        self.status_label.configure(text="Keep trying!")
        self.guesses_label.configure(text=f"Guesses left: {gd.MAX_GUESSES}")
        
        # Clear and enable input
        self.guess_entry.delete(0, "end")
        self.guess_entry.configure(state="normal")
        self.guess_btn.configure(state="normal")
        
        # Clear history
        self.guess_history.configure(state="normal")
        self.guess_history.delete("1.0", "end")
        self.guess_history.configure(state="disabled")
        
        # Update button states
        self.new_btn.configure(state="disabled")
        self.give_up_btn.configure(state="normal")
    
    def _on_guess(self):
        """Handle guess submission"""
        if not self.game_state or not self.game_state.active:
            return
        
        guess = self.guess_entry.get().strip()
        
        if not guess:
            self.status_label.configure(text="Please enter a guess.")
            return
        
        if not self.data_manager.is_valid_guess(guess):
            self.status_label.configure(text="Invalid movie title. Try again.")
            return
        
        # Process guess
        is_correct = self.game_state.make_guess(guess)
        
        # Update UI
        self._update_guess_history(guess)
        self.guesses_label.configure(text=f"Guesses left: {self.game_state.guesses_remaining}")
        self.hint_panel.update(self.game_state)
        
        # Check game state
        if is_correct:
            self._end_game(won=True)
        elif not self.game_state.active:
            self._end_game(won=False)
        else:
            self.status_label.configure(text="Keep trying!")
        
        self.guess_entry.delete(0, "end")
    
    def _update_guess_history(self, guess: str):
        """Add guess to history display"""
        self.guess_history.configure(state="normal")
        self.guess_history.insert("end", f"Guess {self.game_state.guesses_made}: {guess}\n")
        self.guess_history.configure(state="disabled")
        self.guess_history.see("end")
    
    def _end_game(self, won: bool):
        """End the current game"""
        if not self.game_state:
            return
        
        # Disable input
        self.guess_entry.configure(state="disabled")
        self.guess_btn.configure(state="disabled")
        self.new_btn.configure(state="normal")
        self.give_up_btn.configure(state="disabled")
        
        # Show result
        self.title_label.configure(text=f"Title: {self.game_state.movie.title}")
        
        if won:
            self.status_label.configure(text="Correct! Press 'New Game' to play again.")
        else:
            self.status_label.configure(
                text=f"Game over! The movie was: {self.game_state.movie.title}"
            )
    
    def _give_up(self):
        """Handle give up action"""
        if self.game_state and self.game_state.active:
            self.game_state.active = False
            self._end_game(won=False)