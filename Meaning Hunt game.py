import random

"""
This function creates the vocabulary matrix
It returns a nested list (matrix) with term, definition and hint
"""

def vocabulary_matrix():
    vocabulary_matrix = [
        ["input", "Predefined function to ask data to the user", "starts with in"],
        ["int", "Used for whole numbers", "like 1, 2, 3"],
        ["float", "Used for decimal numbers", "like 3.5"],
        ["str", "Used for text", "uses quotes"],
        ["loop", "Repeats the code many times", "for or while"],
        ["if", "Conditional for decisions", "checks True or False"],
        ["print", "Function to show text on screen", "you use it a lot"],
        ["list", "Used to store many variables", "uses brackets []"]
    ]
    return vocabulary_matrix

"""
This function loads vocabulary from a file
If the file doesn't exist, it creates it with the original matrix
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
            matrix = vocabulary_matrix()
    except FileNotFoundError:
        matrix = vocabulary_matrix()
        save_vocabulary_to_file(matrix)
    return matrix

"""
This function saves the vocabulary matrix to a file
"""

def save_vocabulary_to_file(matrix):
    file = open("vocabulary.txt", "w", encoding="utf-8")
    for row in matrix:
        file.write(f"{row[0]},{row[1]},{row[2]}\n")
    file.close()
    print("Vocabulary saved to vocabulary.txt")

"""
This function saves the game results to a file
"""

def save_results_to_file(score, total, correct_list, wrong_list):
    file = open("results.txt", "a", encoding="utf-8")
    percent = (score / total) * 100
    file.write(f"Score: {score}/{total} - {percent:.1f}% - Correct: {', '.join(correct_list)} - Wrong: {', '.join(wrong_list)}\n")
    file.close()
    print("Results saved to results.txt")

"""
This function chooses a random question from the matrix
returns term, definition and hint
"""

def random_question(vocabulary_matrix):
    correct_term, correct_definition, hint = random.choice(vocabulary_matrix)
    return correct_term, correct_definition, hint

"""
This function checks if the answer is correct
it uses string functions to compare without caring about the capital letters
"""

def check_the_answer(player_answer, correct_term):
    player_answer = player_answer.strip().lower()
    correct_term = correct_term.strip().lower()
    if player_answer == correct_term:
        return True
    else:
        return False
    
"""
Main function of the game with files and menu
"""

def main():
    matrix = load_vocabulary_from_file()
    while True:
        print("\n--- MENU ---")
        print("1. Play game")
        print("2. See vocabulary matrix")
        print("3. Add new term (and save to file)")
        print("4. Exit")
        option = input("Choose an option: ").strip()
        if option == "1":
            total_input = input(f"How many rounds do you want to play? (1-{len(matrix)}): ")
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
            correct_list = []
            wrong_list = []
            for i in range(total):
                correct_term, correct_definition, hint = random_question(matrix)
                print("\nWhat is the correct term for this definition?")
                print(correct_definition)
                player_answer = input("Answer: ")
                if player_answer.strip() == "":
                    print("You didn't give an answer, that counts as incorrect")
                    print(f"The answer was {correct_term}")
                    print(f"Hint: {hint}")
                    wrong_list.append(correct_term)
                else:
                    if check_the_answer(player_answer, correct_term):
                        print("CORRECT!!!")
                        score = score + 1
                        correct_list.append(correct_term)
                    else:
                        print(f"INCORRECT, you said {player_answer}")
                        print(f"The right answer was {correct_term}")
                        print(f"Hint for next time: {hint}")
                        wrong_list.append(correct_term)
                print(f"Score: {score}")
            average = score / total
            percent = average * 100
            lost = total - score
            print("\n--- Final Results ---")
            print(f"Final Score: {score} out of {total}")
            print(f"You got {percent} % correct")
            print(f"You lost {lost}")
            print("Correct answers: " + ", ".join(correct_list))
            print("Wrong answers: " + ", ".join(wrong_list))
            if percent >= 70:
                print("GOOD JOB!!!")
            else:
                print("Keep studying")
            save_results_to_file(score, total, correct_list, wrong_list)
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
            print("BYEE!!!")
            break
        else:
            print("Invalid option, try again")

main()
