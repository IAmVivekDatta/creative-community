import time
import sys
import os

# File to save progress
PROGRESS_FILE = "progress.txt"

def print_slow(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_header(text):
    print("=" * 60)
    print(text.center(60))
    print("=" * 60)

def print_success(text):
    print("\n[+] " + text + "\n")

def print_error(text):
    print("\n[-] " + text + "\n")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def save_progress(level):
    with open(PROGRESS_FILE, "w") as f:
        f.write(str(level))

def load_progress():
    if os.path.isfile(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            try:
                lvl = int(f.read())
                if lvl < 0 or lvl > 3:
                    return 0
                return lvl
            except Exception as e:
                print(f"Error loading progress: {e}")
                return 0
    return 0

class Question:
    def __init__(self, prompt, answer_checker, hints=None):
        self.prompt = prompt
        self.answer_checker = answer_checker
        self.hints = hints or []
        self.hinted = False
    
    def ask(self):
        attempts = 3
        while attempts > 0:
            print_slow(self.prompt)
            user_answer = input("> ").strip()
            if self.answer_checker(user_answer):
                print_success("Correct!")
                return True
            else:
                attempts -= 1
                print_error(f"Wrong answer! Attempts left: {attempts}")
                if self.hints and not self.hinted:
                    print_slow(f"HINT: {self.hints[0]}")
                    self.hinted = True
        print_error("No attempts left. You failed this level.")
        return False

def easy_questions():
    return [
        Question(
            prompt="Level 1 - Easy:\nWhat is 5 + 3?",
            answer_checker=lambda a: a == "8",
            hints=["It's a single-digit number, greater than 7."]
        ),
        Question(
            prompt="Level 2 - Easy:\nUnscramble 'LPAEP'. What is the word?",
            answer_checker=lambda a: a.lower() == "apple",
            hints=["It's a kind of fruit."]
        ),
        Question(
            prompt="Level 3 - Easy:\nSolve the riddle:\n'What has keys but can't open locks?'",
            answer_checker=lambda a: a.lower() in ["piano", "a piano"],
            hints=["It makes music."]
        ),
    ]

def medium_questions():
    return [
        Question(
            prompt="Level 1 - Medium:\nWhat is the next number in sequence?\n2, 4, 8, 16, ?",
            answer_checker=lambda a: a == "32",
            hints=["It's double the previous number."]
        ),
        Question(
            prompt="Level 2 - Medium:\nUnscramble 'SENOT'. What's the word?",
            answer_checker=lambda a: a.lower() == "notes",
            hints=["Used in music and education."]
        ),
        Question(
            prompt="Level 3 - Medium:\nRiddle:\n'I speak without a mouth and hear without ears. I have nobody, but I come alive with the wind. What am I?'",
            answer_checker=lambda a: a.lower() == "echo",
            hints=["You hear it in caves and canyons."]
        ),
    ]

def advanced_questions():
    return [
        Question(
            prompt="Level 1 - Advanced:\nWhat is 15% of 200?",
            answer_checker=lambda a: a == "30",
            hints=["15% means 15 out of 100."]
        ),
        Question(
            prompt="Level 2 - Advanced:\nUnscramble this: 'RAPTHYO'. What's the word?",
            answer_checker=lambda a: a.lower() in ["orpathy", "portray"],
            hints=["It's a word that means to depict or represent."]
        ),
        Question(
            prompt="Level 3 - Advanced:\nSolve the riddle:\n'I am not alive, but I grow; I don't have lungs, but I need air; I don't have a mouth, but water kills me. What am I?'",
            answer_checker=lambda a: a.lower() == "fire",
            hints=["It's hot and bright."]
        ),
    ]

def welcome_screen():
    clear_screen()
    banner = """
    ==============================================
                 WELCOME TO THE LEVEL UNLOCK
                       QUIZ GAME!
    ==============================================
    Try to solve puzzles to unlock next levels.
    Your progress will be saved.

    Good luck!
    """
    print(banner)
    time.sleep(2)

def choose_difficulty():
    clear_screen()
    print_header("CHOOSE DIFFICULTY LEVEL")
    print("1. Easy")
    print("2. Medium")
    print("3. Advanced\n")
    while True:
        choice = input("Select difficulty (1-3): ").strip()
        if choice == "1":
            return "easy"
        elif choice == "2":
            return "medium"
        elif choice == "3":
            return "advanced"
        else:
            print_error("Invalid choice. Please select 1, 2, or 3.")

def display_level_locked(level_num):
    print_error(f"Level {level_num} is locked. Complete previous level(s) first.")

def display_level_unlocked(level_num):
    print_success(f"Level {level_num} unlocked! Let's go!")

def game_over():
    print_header("GAME OVER")
    print("Thanks for playing. Come back soon!")
    sys.exit(0)

def main_menu():
    print_header("MAIN MENU")
    print("1. Start New Game")
    print("2. Continue from Last Progress")
    print("3. Reset Progress")
    print("4. Exit\n")
    while True:
        choice = input("Choose option (1-4): ").strip()
        if choice in ['1', '2', '3', '4']:
            return choice
        else:
            print_error("Invalid input. Choose 1-4.")

def reset_progress():
    if os.path.isfile(PROGRESS_FILE):
        os.remove(PROGRESS_FILE)
        print_success("Progress reset.")
    else:
        print("No progress to reset.")
    time.sleep(1)

def run_level(level_num, question):
    clear_screen()
    print_header(f"LEVEL {level_num}")
    success = question.ask()
    return success

def main():
    welcome_screen()

    while True:
        choice = main_menu()
        if choice == '1':
            difficulty = choose_difficulty()
            progress = 0
            save_progress(progress)
            break
        elif choice == '2':
            progress = load_progress()
            if progress == 0:
                print_error("No saved progress found. Start a new game.")
                time.sleep(1.5)
            else:
                print("WARNING: Difficulty info lost on progress save, please reselect difficulty.")
                difficulty = choose_difficulty()
                break
        elif choice == '3':
            reset_progress()
        else:
            print_slow("Exiting game, goodbye!")
            sys.exit()

    if difficulty == "easy":
        questions = easy_questions()
    elif difficulty == "medium":
        questions = medium_questions()
    else:
        questions = advanced_questions()

    while progress < len(questions):
        level_num = progress + 1
        display_level_unlocked(level_num)
        success = run_level(level_num, questions[progress])
        if success:
            progress += 1
            save_progress(progress)
            print_success(f"Congratulations! Level {level_num} completed.")
            time.sleep(1)
        else:
            print_error(f"You did not pass Level {level_num}. Try again later.")
            break

    if progress == len(questions):
        print_header("CONGRATULATIONS!")
        print_success("You've completed all levels for this difficulty!")
        print("Thank you for playing.\n")
        reset_progress()

if __name__ == "__main__":
    main()
