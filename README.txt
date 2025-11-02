================================================================================
                            MOVIE WORDLE - README
================================================================================

OVERVIEW
--------
Movie Wordle is a quote-driven guessing game that challenges players to 
identify movies based on memorable quotes. The game provides progressive hints to help players 
guess the correct movie title.


PROJECT STRUCTURE
-----------------
The project is organized into modular Python files for clean separation 
of concerns:

main.py
    - Entry point for the application
    - Creates and launches the main game UI window
    - Run this file to start the game

game_data.py
    - Defines the Movie class representing movie metadata (title, quote, 
      year, genre, director, stars)
    - Implements MovieDataManager class for loading and managing movie data
    - Validates player guesses against allowed movie titles

game_state.py
    - Manages the state of a single game session
    - Tracks current movie, number of guesses made, and game status
    - Processes player guesses and determines win/loss conditions
    - Maintains guess counter and active game flag

game_ui.py
    - Implements the CustomTkinter GUI interface
    - Handles user input validation and game flow

movie_answers.csv
    - Contains the pool of movie titles used as answers
    - Columns: title, difficulty, year, quote, genre, director, stars
    - Each row represents one possible movie to guess
    - Movies are categorized by difficulty level

movie_guesses.csv
    - Contains all valid movie titles that players can type as guesses
    - Larger dataset than movie_answers.csv (includes answers plus additional 
      valid movie titles)
    - Ensures players can guess any reasonable movie title, not just the 
      answer pool


INSTALLATION & SETUP
--------------------
1. Ensure Python 3.7 or higher is installed

2. Install required dependencies:
   pip install customtkinter

3. Verify all project files are in the same directory:
   - main.py
   - game_data.py
   - game_state.py
   - game_ui.py
   - movie_answers.csv
   - movie_guesses.csv


RUNNING THE GAME
----------------
1. Open a terminal/command prompt

2. Navigate to the project directory:
   cd path/to/movie-wordle

3. Run the main file:
   python main.py

4. The game window will open automatically


HOW TO PLAY
-----------
1. Click "New Game" to start

2. Select your preferred difficulty (Easy/Medium/Hard)

3. Read the movie quote hint displayed at the top

4. Type your guess in the input field and press Enter or click "Guess"
   - Guesses must match valid movie titles (spaces and punctuation are 
     ignored during comparison)
   - Example: "The Godfather Part II" can be entered as "thegodfather2" 
     or "the god father 2"

5. After each guess:
   - Your guess appears in the history log
   - Additional hints unlock progressively (year, genre, director, stars)
   - Guesses remaining counter updates

6. You have 6 guesses to identify the movie

7. Game ends when:
   - You guess correctly (win)
   - You run out of guesses (loss)
   - You click "Give Up"

8. Click "New Game" to play again with a different movie


ADVANCED TOPICS USED
--------------------
This project demonstrates the following advanced Python concepts:

More Flow Control (Week 8)
    - Conditional logic with if/elif/else for game state management
    - Early returns in validation functions
    - Loop control for data processing

File I/O (Week 9)
    - CSV file reading using csv.DictReader
    - Loading movie metadata from external data files
    - Dynamic data-driven gameplay

Multi-Dimensional Lists (Week 12)
    - Dictionary-based data structures for movie metadata
    - Nested data organization (difficulty buckets containing movie lists)

================================================================================