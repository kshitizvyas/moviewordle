
from game_data import MovieDataManager
from game_ui import MovieWordleGameUI
# --------------------------
# Entry Point
# --------------------------

def main():
    """Application entry point"""
    
    # Initialize data manager
    data_manager = MovieDataManager(
        "movie_answers.csv",
        "movie_guesses.csv"
    )
    
    # Create and run app
    app = MovieWordleGameUI(data_manager)
    app.mainloop()

if __name__ == "__main__":
    main()