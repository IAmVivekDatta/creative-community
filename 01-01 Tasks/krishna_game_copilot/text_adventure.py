import time

# ASCII Art for the game
INTRO_ART = r"""
  ____  _                 _             _             
 |  _ \| |               | |           | |            
 | |_) | | ___   ___ __ _| |_ ___  _ __| |_ ___  _ __ 
 |  _ <| |/ _ \ / __/ _` | __/ _ \| '__| __/ _ \| '__|
 | |_) | | (_) | (_| (_| | || (_) | |  | || (_) | |   
 |____/|_|\___/ \___\__,_|\__\___/|_|   \__\___/|_|   
"""

WIN_ART = r"""
 __   __            _    _ _       _ 
 \ \ / /           | |  | (_)     | |
  \ V /___  _   _  | |  | |_ _ __ | |
   \ // _ \| | | | | |  | | | '_ \| |
   | | (_) | |_| | | |__| | | | | |_|
   \_/\___/ \__,_|  \____/|_|_| |_(_)
"""

LOSE_ART = r"""
 __   __            _                    _ 
 \ \ / /           | |                  | |
  \ V /___  _   _  | |     ___  ___  ___| |
   \ // _ \| | | | | |    / _ \/ __|/ _ \ |
   | | (_) | |_| | | |___| (_) \__ \  __/_|
   \_/\___/ \__,_| \_____/\___/|___/\___(_)
"""

# Game state
player = {
    'health': 100,
    'score': 0,
    'inventory': []
}

# Room navigation map
game_map = {
    'entrance': {
        'desc': "You stand at the mossy entrance of the Forgotten Temple. Two paths lie ahead: left (dark corridor) or right (sunlit hallway).",
        'choices': {'left': 'dark_corridor', 'right': 'sunlit_hallway'}
    },
    'dark_corridor': {
        'desc': "The corridor is pitch black. You hear a hiss. Do you light a torch or proceed in the dark?",
        'choices': {'light torch': 'snake_room', 'proceed': 'trap_room'}
    },
    'sunlit_hallway': {
        'desc': "Sunlight reveals ancient murals. A pedestal holds a shimmering gem. Do you take the gem or ignore it?",
        'choices': {'take gem': 'cursed_gem', 'ignore': 'garden'}
    },
    'snake_room': {
        'desc': "A giant snake blocks your path! Do you fight or run?",
        'choices': {'fight': 'fight_snake', 'run': 'entrance'}
    },
    'trap_room': {
        'desc': "You fall into a pit of spikes!",
        'choices': {}
    },
    'cursed_gem': {
        'desc': "The gem curses you! You feel weak.",
        'choices': {'continue': 'garden'}
    },
    'garden': {
        'desc': "You find a peaceful garden. A wise sage offers you a riddle. Solve it to win. What walks on four legs in the morning, two at noon, and three in the evening?",
        'choices': {'man': 'win', 'human': 'win', 'answer': 'win', 'other': 'lose'}
    },
    'fight_snake': {
        'desc': "You bravely fight the snake!",
        'choices': {'continue': 'treasure_room'}
    },
    'treasure_room': {
        'desc': "You find the hidden treasure! You win!",
        'choices': {}
    },
    'win': {
        'desc': "Congratulations! You have won the game!",
        'choices': {}
    },
    'lose': {
        'desc': "You have lost the game.",
        'choices': {}
    }
}

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def update_stats(event):
    if event == 'trap_room':
        player['health'] = 0
        slow_print("You lost all your health!")
    elif event == 'cursed_gem':
        player['health'] -= 30
        slow_print("You feel your health drop to " + str(player['health']))
    elif event == 'fight_snake':
        player['health'] -= 20
        player['score'] += 50
        slow_print("You slay the snake but lose some health. Health: {} Score: {}".format(player['health'], player['score']))
    elif event == 'treasure_room':
        player['score'] += 100
        slow_print("You gain 100 points! Score: {}".format(player['score']))
    elif event == 'win':
        player['score'] += 200
    elif event == 'lose':
        player['health'] = 0

def play_game():
    print(INTRO_ART)
    slow_print("Welcome to the Forgotten Temple Adventure!")
    current_room = 'entrance'
    while True:
        room = game_map[current_room]
        slow_print("\n" + room['desc'])
        if current_room == 'trap_room':
            update_stats('trap_room')
            print(LOSE_ART)
            break
        if current_room == 'cursed_gem':
            update_stats('cursed_gem')
        if current_room == 'fight_snake':
            update_stats('fight_snake')
        if current_room == 'treasure_room':
            update_stats('treasure_room')
            print(WIN_ART)
            break
        if current_room == 'win':
            update_stats('win')
            print(WIN_ART)
            break
        if current_room == 'lose' or player['health'] <= 0:
            update_stats('lose')
            print(LOSE_ART)
            break
        if not room['choices']:
            print("Game Over.")
            break
        slow_print(f"Health: {player['health']} | Score: {player['score']}")
        slow_print("Choices: " + ", ".join(room['choices'].keys()))
        choice = input(">> ").strip().lower()
        # Special handling for riddle
        if current_room == 'garden':
            if choice in ['man', 'human', 'answer']:
                current_room = 'win'
                continue
            else:
                current_room = 'lose'
                continue
        if choice in room['choices']:
            current_room = room['choices'][choice]
        else:
            slow_print("Invalid choice. Try again.")

def main():
    play_game()
    slow_print("Thanks for playing!")

if __name__ == "__main__":
    main()
