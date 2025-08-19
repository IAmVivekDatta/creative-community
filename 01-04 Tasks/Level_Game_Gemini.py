import time
import os

def clear_screen():
    """Clears the console for better readability."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_slow(text, delay=0.03):
    """Prints text character by character for a cinematic effect."""
    for character in text:
        print(character, end='', flush=True)
        time.sleep(delay)
    print()

def level1():
    """
    Level 1: A simple math question.
    Returns True if solved correctly, False otherwise.
    """
    clear_screen()
    print_slow("--- Level 1: The Guardian's Riddle ---")
    print_slow("A wise old sage asks: 'What is 15 multiplied by 3?'")
    try:
        answer = int(input("Your answer: "))
        if answer == 45:
            print_slow("Correct! The sage nods approvingly.")
            return True
        else:
            print_slow("Incorrect. The sage shakes his head.")
            return False
    except ValueError:
        print_slow("That's not a number! Try again next time.")
        return False

def level2():
    """
    Level 2: A word puzzle.
    Returns True if solved correctly, False otherwise.
    """
    clear_screen()
    print_slow("--- Level 2: The Whispering Woods ---")
    print_slow("A faint voice whispers: 'I have cities, but no houses; forests, but no trees; and water, but no fish. What am I?'")
    print_slow("Hint: Think about what you use to find places.")
    answer = input("Your answer: ").strip().lower()
    if answer == "map" or answer == "maps":
        print_slow("Excellent! The path through the woods becomes clear.")
        return True
    else:
        print_slow("Not quite. The woods remain dense and confusing.")
        return False

def level3():
    """
    Level 3: A simple input-based task.
    Returns True if solved correctly, False otherwise.
    """
    clear_screen()
    print_slow("--- Level 3: The Final Gate ---")
    print_slow("To open the final gate, you must speak the ancient word. Type 'OM' to proceed.")
    answer = input("Your answer: ").strip().upper()
    if answer == "OM":
        print_slow("The gate shimmers and opens wide. You have reached the end!")
        return True
    else:
        print_slow("The gate remains sealed. The word is not correct.")
        return False

def game_start():
    """Manages the flow of the game levels."""
    print_slow("Welcome to the Level Unlock Challenge!")
    time.sleep(1)

    # Variable to track current progress
    # 0: Not started, 1: Level 1 complete, 2: Level 2 complete, 3: Level 3 complete
    player_progress = 0

    # Try Level 1
    if level1():
        print_slow("\nLevel 1 Complete! Level 2 Unlocked!")
        player_progress = 1
        time.sleep(2)
        
        # Try Level 2 if Level 1 was completed
        if level2():
            print_slow("\nLevel 2 Complete! Level 3 Unlocked!")
            player_progress = 2
            time.sleep(2)

            # Try Level 3 if Level 2 was completed
            if level3():
                print_slow("\nLevel 3 Complete! You have finished all levels!")
                player_progress = 3
            else:
                print_slow("\nLevel 3 Locked. You need to complete the current level to proceed.")
        else:
            print_slow("\nLevel 2 Locked. You need to complete the current level to proceed.")
    else:
        print_slow("\nLevel 1 Locked. You need to complete the current level to proceed.")

    print_slow(f"\nYour final progress: You completed {player_progress} out of 3 levels.")
    print_slow("Thank you for playing!")
    time.sleep(3)

if __name__ == "__main__":
    game_start()
