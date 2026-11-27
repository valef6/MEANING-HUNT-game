### Meaning Hunt - Game

### Detailed Description of the Problem (Context):
Many students forget programming terms like int, str, list or loop because they only read them, they don't practice them.
This makes it hard to understand code, to answer exams and to write programs.
We need a fun and simple way to practice vocabulary and remember the terms.

### Description of the Solution:
I created Meaning Hunt - Game in Python, which is basically a vocabulary game.
The game shows a definition and the player has to guess the correct term. The player can ask for a free hint, earn points, see a streak bonus, save results, and see a progress graph.
The vocabulary is saved in a file so the player can add new terms, in this way the player can also put terms that are useful for him to study and learn.


### What are the features?
- Menu with 7 options: play game, see vocabulary matrix, add new term, how to play, see saved results, see progress graph, Exit.
- Random questions: every game is different
- Free hint: it doesn´t affect the points
- Points system: 10 base points + streak bonus (streak ** 2)
- Streak system: if you answer wrong, your streak goes back to 0
- Files: vocabulary is saved in vocabulary.txt and results are saved in results.txt
- Error handling: if a file does not exist, the program creates it
- Progress graph: bar chart with points per game using matplotlib
- Input validation: if the user writes a wrong number or an empty answer, the program does not crash
- Final statistics: percent, average points per round, remainder and accuracy

### How to Use It?
- Option 1 - Play game: Choose how many rounds you want to play, read the definition, ask for a free hint if you want, and answer the term.
- Option 2 - See vocabulary matrix: See all terms, definitions and hints.
- Option 3 - Add new term: Write term, definition and hint. It saves automatically in vocabulary.txt.
- Option 4 - How to play: See instructions and points system.
- Option 5 - See saved results: See all past games saved in results.txt.
- Option 6 - See progress graph: See a bar chart with your points per game.
- Option 7 - Exit: Close the game.

### Points examples:
- 1st correct in a row = 10 + 1 = 11 points
- 2nd correct in a row = 10 + 4 = 14 points
- 3rd correct in a row = 10 + 9 = 19 points

### How Does the User Execute It? (On Terminal - HP / Windows)

We suppose the user already has Python installed on the HP computer.

### Step 1: Open the Terminal
1. Open the folder MEANING-HUNT game on the HP computer
2. Click on the address bar at the top of the folder
3. Write cmd and press Enter
4. The Terminal will open (the black window that appears) already in the correct folder

### Step 2: Run the game
In the Terminal, write:
python meaning_hunt.py

### Step 3: Play
The menu will appear in the Terminal:
1. Play game
2. See vocabulary matrix
3. Add new term
4. How to play - Points system
5. See saved results
6. See progress graph
7. Exit

Write the number of the option and press Enter.

When you play, the program will create 2 files automatically:
- vocabulary.txt - to save the vocabulary
- results.txt - to save your results

### Technical Dependencies
- Python 3 - programming language used to run the game
- random - standard library to choose random questions
- matplotlib.pyplot - library to draw the progress graph

### Files Created by the Program
- vocabulary.txt - file to save vocabulary
- results.txt - file to save game results

