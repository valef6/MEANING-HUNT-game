import random

import matplotlib.pyplot as plt

"""
This function creates the vocabulary matrix
It returns a nested list with term, definition and hint
"""
def vocabulary_matrix():
    matrix = [
        ["input", "Predefined function to ask data to the user",
         "starts with in"],
        ["int", "Used for whole numbers", "like 1, 2, 3"],
        ["float", "Used for decimal numbers", "like 3.5"],
        ["str", "Used for text", "uses quotes"],
        ["loop", "Repeats the code many times", "for or while"],
        ["if", "Conditional for decisions", "checks True or False"],
        ["print", "Function to show text on screen", "you use it a lot"],
        ["list", "Used to store many variables", "uses brackets []"]
    ]
    return matrix

"""
This function loads the vocabulary from a file
If the file doesn't exist, it creates it with the original matrix
It uses error handling for FileNotFoundError and OSError
"""
def load_vocabulary_from_file():
    matrix = []
    try:
        file = open("vocabulary.txt", "r", encoding="utf-8")
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            if len(parts) == 3:
                term = parts[0].strip()
                definition = parts[1].strip()
                hint = parts[2].strip()
                matrix.append([term, definition, hint])
        file.close()
        if len(matrix) == 0:
            print("vocabulary.txt is empty, loading default vocabulary.")
            matrix = vocabulary_matrix()
    except FileNotFoundError:
        print("vocabulary.txt not found, creating it with default vocabulary.")
        matrix = vocabulary_matrix()
        save_vocabulary_to_file(matrix)
    except OSError:
        print("Error reading vocabulary.txt, loading default vocabulary.")
        matrix = vocabulary_matrix()
    return matrix

"""
This function saves the vocabulary matrix to a file
It uses error handling in case the file can not be written
"""
def save_vocabulary_to_file(matrix):
    try:
        file = open("vocabulary.txt", "w", encoding="utf-8")
        for row in matrix:
            file.write(f"{row[0]},{row[1]},{row[2]}\n")
        file.close()
        print("Vocabulary saved to vocabulary.txt")
    except OSError:
        print("Error: Could not save vocabulary.txt")

"""
This function calculates points for one round
You start with 10 points, and you get more if you win many times in a row
The hint is free and does not affect the points.
    Input: is_correct, streak
    Algorithm:
    1. Set base_points = 10
    2. Calculate streak_bonus = streak ** 2
    3. Calculate points = base_points + streak_bonus
    4. If is_correct is False, points = 0
    Output: Points earned in that round
"""
def calculate_points(is_correct, streak):
    base_points = 10
    streak_bonus = streak ** 2
    points = base_points + streak_bonus
    if not is_correct:
        points = 0
    return points

"""
This function calculates the final statistics
    Input: score, total, total_points
    Algorithm:
    1. Calculate percent = (score / total) * 100
    2. Calculate average_points = total_points // total
    3. Calculate remainder = total_points % total
    4. Calculate accuracy = (score ** 2) / (total ** 2) * 100
    Output: percent, average_points, remainder, accuracy
"""
def calculate_statistics(score, total, total_points):
    percent = (score / total) * 100
    average_points = total_points // total
    remainder = total_points % total
    accuracy = (score ** 2) / (total ** 2) * 100
    return percent, average_points, remainder, accuracy

"""
This function saves the game results to a file
It uses error handling in case the file cannot be written
"""
def save_results_to_file(score, total, correct_list, wrong_list,
                         total_points):
    try:
        file = open("results.txt", "a", encoding="utf-8")
        percent = (score / total) * 100
        file.write(
            f"Score: {score}/{total} - {percent:.1f}% - "
            f"Points: {total_points} - "
            f"Correct: {', '.join(correct_list)} - "
            f"Wrong: {', '.join(wrong_list)}\n"
        )
        file.close()
        print("Results saved to results.txt")
    except OSError:
        print("Error: Could not save results.txt")

"""
This function shows the contents of results.txt
It uses error handling if the file does not exist yet
"""
def show_results_file():
    print("\n--- SAVED RESULTS ---")
    try:
        file = open("results.txt", "r", encoding="utf-8")
        content = file.read().strip()
        file.close()
        if content == "":
            print("No results yet. Play a game first!")
        else:
            print(content)
    except FileNotFoundError:
        print("No results yet. Play a game first to create results.txt")
    except OSError:
        print("Error: Could not read results.txt")

"""
This function shows a graph with your progress
It reads results.txt and uses matplotlib to draw a bar chart
with the points of each game you have played
"""
def show_progress_graph():
    points_list = []
    try:
        file = open("results.txt", "r", encoding="utf-8")
        for line in file:
            if "Points:" in line:
                parts = line.split("Points:")
                points_part = parts[1].split("-")[0].strip()
                points_list.append(int(points_part))
        file.close()
    except FileNotFoundError:
        print("No results yet. Play a game first to see your graph!")
        return
    except OSError:
        print("Error: Could not read results.txt")
        return

    if len(points_list) == 0:
        print("No results yet. Play a game first to see your graph!")
        return

    games = list(range(1, len(points_list) + 1))

    plt.figure()
    plt.bar(games, points_list)
    plt.title("Your Progress - Points per Game")
    plt.xlabel("Game Number")
    plt.ylabel("Total Points")
    plt.xticks(games)
    plt.grid(axis="y")
    plt.show()
    print("Graph closed. Keep playing to improve!")

"""
This function chooses a random question from the matrix
returns term, definition and hint
    Input: Matrix with vocabulary
    Algorithm:
    1. Use random.choice(matrix) to pick one row
    2. Get term from row [0]
    3. Get definition from row [1]
    4. Get hint from row [2]
    Output: term, definition, hint
"""
def random_question(matrix):
    correct_term, correct_definition, hint = random.choice(matrix)
    return correct_term, correct_definition, hint

"""
This function checks if the answer is correct
it uses string functions to compare without caring about
the capital letters
    Input: player_answer, correct_term
    Algorithm:
    1. Remove spaces with strip() on both answers
    2. Convert both to lowercase with lower()
    3. Compare if they are equal
    Output: True if correct, False if incorrect

"""
def check_the_answer(player_answer, correct_term):
    player_answer = player_answer.strip().lower()
    correct_term = correct_term.strip().lower()
    return player_answer == correct_term

"""
This function shows the instructions and how the points system works
"""
def show_instructions():
    print("\n--- HOW TO PLAY ---")
    print("1. Choose how many rounds you want to play.")
    print("2. Read the definition and guess the correct term.")
    print("3. You can ask for a FREE hint, it does not affect your points.")
    print("4. If you answer wrong, you get 0 points and your streak goes back to 0.")
    print("\n--- POINTS SYSTEM ---")
    print("Base points: 10 points for each correct answer.")
    print("Streak bonus: streak ** 2")
    print("Example: 1st correct in a row = 10 + 1 = 11 points")
    print("Example: 2nd correct in a row = 10 + 4 = 14 points")
    print("Example: 3rd correct in a row = 10 + 9 = 19 points")
    print("At the end you will see your total points and average points per round.")

"""
Main function of the game with files and menu
    Input: User chooses an option from the menu (1-7)
    Algorithm:
    1. Load vocabulary from file
    2. Show menu
    3. Ask for option
    4. If option is 1, start game loop
    5. If option is 7, exit game
    6. If invalid, show error and return to menu
    Output: Game starts, shows results, or exits
"""
def main():
    matrix = load_vocabulary_from_file()
    while True:
        print("\n--- MENU ---")
        print("1. Play game")
        print("2. See vocabulary matrix")
        print("3. Add new term (and save to file)")
        print("4. How to play - Points system")
        print("5. See saved results (results.txt)")
        print("6. See progress graph")
        print("7. Exit")
        option = input("Choose an option: ").strip()
        if option == "1":
            total_input = input(
                f"How many rounds do you want to play? (1-{len(matrix)}): "
            )
            if not total_input.isdigit():
                print("Not a number, we will use 3 rounds")
                total = 3
            else:
                total = int(total_input)
                if total > len(matrix):
                    total = len(matrix)
                if total < 1:
                    total = 3
            score = 0
            streak = 0
            total_points = 0
            correct_list = []
            wrong_list = []
            for round_number in range(total):
                correct_term, correct_definition, hint = random_question(matrix)
                print(f"\n--- Round {round_number + 1} of {total} ---")
                print("What is the correct term for this definition?")
                print(correct_definition)
                want_hint = input(
                    "Do you want a free hint? (y/n): "
                ).strip().lower()
                if want_hint == "y":
                    print(f"Hint: {hint}")

                player_answer = input("Answer: ")
                if player_answer.strip() == "":
                    print("You didn't give an answer, that counts as incorrect")
                    print(f"The answer was {correct_term}")
                    streak = 0
                    wrong_list.append(correct_term)
                else:
                    if check_the_answer(player_answer, correct_term):
                        print("CORRECT!!!")
                        score += 1
                        streak += 1
                        points = calculate_points(True, streak)
                        total_points += points
                        print(f"You earned {points} points! Streak: {streak}")
                        correct_list.append(correct_term)
                    else:
                        print(f"INCORRECT, you said {player_answer}")
                        print(f"The right answer was {correct_term}")
                        print(f"Hint for next time: {hint}")
                        streak = 0
                        wrong_list.append(correct_term)
                print(f"Score: {score} | Total points: {total_points}")
            lost = total - score
            percent, avg_points, remainder, accuracy = calculate_statistics(
                score, total, total_points
            )
            print("\n--- Final Results ---")
            print(f"Final Score: {score} out of {total}")
            print(f"You got {percent:.1f} % correct")
            print(f"You lost {lost}")
            print(
                f"Total points: {total_points} | "
                f"Average points per round: {avg_points} "
                f"(remainder {remainder})"
            )
            print(f"Accuracy: {accuracy:.1f}%")
            print("Correct answers: " + ", ".join(correct_list))
            print("Wrong answers: " + ", ".join(wrong_list))
            if percent >= 70:
                print("GOOD JOB!!!")
            else:
                print("Keep studying")
            save_results_to_file(
                score, total, correct_list, wrong_list, total_points
            )
        elif option == "2":
            print("\n--- Vocabulary Matrix ---")
            for row in matrix:
                print(f"{row[0]} - {row[1]} (Hint: {row[2]})")
        elif option == "3":
            print("\n--- Add new term ---")
            new_term = input("Term: ").strip().lower()
            new_def = input("Definition: ").strip()
            new_hint = input("Hint: ").strip()
            if new_term != "" and new_def != "":
                matrix.append([new_term, new_def, new_hint])
                save_vocabulary_to_file(matrix)
                print(f"Added {new_term}!")
            else:
                print("Error, empty data")
        elif option == "4":
            show_instructions()
        elif option == "5":
            show_results_file()
        elif option == "6":
            show_progress_graph()
        elif option == "7":
            print("BYEE!!!")
            break
        else:
            print("Invalid option, try again")

main()
