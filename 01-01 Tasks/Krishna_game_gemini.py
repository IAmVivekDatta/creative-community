import time

def print_slow(text, delay=0.03):
    """Prints text one character at a time for a more dramatic effect."""
    for character in text:
        print(character, end='', flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    """Clears the console for a cleaner look."""
    # This works for most systems, but might not be universally compatible.
    # It's good enough for a simple command-line game.
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

# ASCII Art for the game's title screen
KRISHNA_ART = r"""
        (       )      _  (      
      ( (     ) )    ( ) |     
     (  .    )  )    | | |_   
    (   (  .  )   )  | |   |  
   (     (    )     ) | |   |_ 
  (      (   )      ) |_|     
 (       (  )       )         
(         (         )
  `-----'  `-----'
  
    KRISHNA'S DIVINE FEATHER
"""

# The main game dictionary, defining all rooms and choices
rooms = {
    'start': {
        'description': "You are a young gopi named Radha, wandering through the mystical forest of Vrindavan. The air is sweet with the fragrance of flowers, and the trees sway gently. You are on a quest to find Krishna's lost peacock feather, a symbol of divine love.",
        'choices': {
            '1': ('Follow the gentle sound of a flute', 'flute_path'),
            '2': ('Walk towards the glistening Yamuna River', 'yamuna_river')
        }
    },
    'flute_path': {
        'description': "You follow the enchanting sound of a flute, your heart filled with devotion. The path leads you to a clearing where a majestic peacock is preening its feathers. It seems to have a message for you.",
        'choices': {
            '1': ('Approach the peacock with kindness', 'peacock_kindness'),
            '2': ('Sing a devotional bhajan to the peacock', 'peacock_bhajan')
        }
    },
    'yamuna_river': {
        'description': "You arrive at the banks of the sacred Yamuna River. The water flows gently, reflecting the clear blue sky. You see a wise sage meditating nearby and a boat floating downstream.",
        'choices': {
            '1': ('Speak to the wise sage', 'sage'),
            '2': ('Swim across the river to the other bank', 'swim_river')
        }
    },
    'peacock_kindness': {
        'description': "You slowly approach the peacock, speaking softly. The peacock looks at you, and you feel a sense of peace. It gives you a single, beautiful feather before flying away.",
        'choices': {
            '1': ('Continue your search', 'start') # Reverts to the start to make the game longer, but you could create a new room.
        }
    },
    'peacock_bhajan': {
        'description': "You sing a beautiful bhajan in praise of Krishna. The peacock listens intently, its head tilted. It seems to appreciate your devotion and flies away, dropping a small, radiant gem. Your Devotion increases.",
        'choices': {
            '1': ('Continue your search', 'forest_path_2')
        }
    },
    'sage': {
        'description': "The wise sage opens his eyes as you approach. He looks at you knowingly and says, 'The path to the feather is not of strength, but of devotion.' He offers you a single lotus flower.",
        'choices': {
            '1': ('Accept the lotus flower', 'accept_lotus'),
            '2': ('Politely decline and thank him', 'decline_lotus')
        }
    },
    'swim_river': {
        'description': "You decide to swim across the swift current of the Yamuna. The journey is difficult, but you make it to the other side, feeling physically stronger. You find a sturdy stick on the ground.",
        'choices': {
            '1': ('Use the stick to continue your journey', 'strong_path')
        }
    },
    'accept_lotus': {
        'description': "You humbly accept the lotus flower. As you hold it, you feel a profound sense of inner peace. Your Devotion increases significantly. You see a faint light emanating from a cave.",
        'choices': {
            '1': ('Enter the cave', 'cave')
        }
    },
    'decline_lotus': {
        'description': "You politely decline the lotus, not wishing to disturb the sage further. He smiles knowingly. You continue on your way.",
        'choices': {
            '1': ('Return to the river bank', 'yamuna_river')
        }
    },
    'forest_path_2': {
        'description': "You walk deeper into the woods, guided by a new inner sense of purpose. You come across a fallen tree blocking your path.",
        'choices': {
            '1': ('Attempt to move the tree with your strength', 'move_tree'),
            '2': ('Pray to Krishna to clear the path', 'pray_tree')
        }
    },
    'move_tree': {
        'description': "You use all your strength to push the tree aside. It takes time, but you succeed. You feel a surge of physical power. You find a small, golden flute on the other side.",
        'choices': {
            '1': ('Continue the journey', 'final_path_1')
        }
    },
    'pray_tree': {
        'description': "You kneel and pray to Krishna, asking for guidance. As you finish your prayer, a sudden gust of wind blows the tree aside. You see a clear path ahead and feel a deep sense of devotion.",
        'choices': {
            '1': ('Continue the journey', 'final_path_2')
        }
    },
    'final_path_1': {
        'description': "The path leads you to a magnificent ancient banyan tree. At its base sits a beautiful peacock feather, shimmering with a divine aura. As you reach for it, a celestial light envelops you. Krishna's voice echoes in your mind: 'Your strength has guided you to this treasure.' You have found the feather!",
        'choices': {} # This is a win state. No choices.
    },
    'final_path_2': {
        'description': "The path leads you to a magnificent ancient banyan tree. At its base sits a beautiful peacock feather, shimmering with a divine aura. As you reach for it, a celestial light envelops you. Krishna's voice echoes in your mind: 'Your devotion has led you to this treasure.' You have found the feather!",
        'choices': {} # This is a win state. No choices.
    },
    'strong_path': {
        'description': "The path leads to a rickety bridge over a deep ravine. It looks unsafe, but you feel strong enough to cross it. Suddenly, a wild bull appears, guarding the bridge.",
        'choices': {
            '1': ('Charge at the bull with your stick', 'bull_charge'),
            '2': ('Try to lure the bull away with food', 'bull_lure')
        }
    },
    'bull_charge': {
        'description': "You charge at the bull, but it's too powerful. It knocks you aside, and you fall into the ravine. You lose...",
        'choices': {} # This is a lose state. No choices.
    },
    'bull_lure': {
        'description': "You remember the lotus flower and try to offer it to the bull. The bull, calmed by the beauty of the flower, moves aside peacefully. You cross the bridge safely. You see a cave ahead.",
        'choices': {
            '1': ('Enter the cave', 'cave')
        }
    },
    'cave': {
        'description': "You enter the dark, damp cave. At the end of the cave is a shrine with a beautiful peacock feather on an altar. A radiant light fills the cave as you reach for the feather. You have found it!",
        'choices': {} # This is a win state. No choices.
    }
}

# Win and lose conditions
win_states = ['final_path_1', 'final_path_2', 'cave']
lose_states = ['bull_charge']

def play_game():
    """The main game function."""
    clear_screen()
    print_slow(KRISHNA_ART, delay=0.005)
    print_slow("\nWelcome, Radha, to the quest for Krishna's Divine Feather.")
    time.sleep(1)

    # Player stats
    player = {
        'current_location': 'start',
        'devotion': 5,
        'strength': 5,
        'inventory': []
    }

    # Main game loop
    while player['current_location'] not in win_states and player['current_location'] not in lose_states:
        current_room = rooms[player['current_location']]
        
        # Display player stats and location description
        print("-" * 50)
        print(f"Location: {player['current_location'].replace('_', ' ').title()}")
        print(f"Devotion: {player['devotion']} | Strength: {player['strength']}")
        print("-" * 50)
        print_slow(current_room['description'])

        # Check for and apply stat changes based on location
        if player['current_location'] == 'peacock_bhajan':
            player['devotion'] += 2
        elif player['current_location'] == 'swim_river':
            player['strength'] += 1
        elif player['current_location'] == 'accept_lotus':
            player['devotion'] += 3
            player['inventory'].append('lotus_flower')
        elif player['current_location'] == 'move_tree':
            player['strength'] += 2

        # Display choices
        print("\nWhat do you do?")
        for key, value in current_room['choices'].items():
            print(f"  [{key}] {value[0]}")

        choice = input("\nEnter your choice: ").strip()

        # Handle user choice
        if choice in current_room['choices']:
            next_location = current_room['choices'][choice][1]
            
            # Special check for a choice with a condition (e.g., bull lure requires lotus)
            if next_location == 'bull_lure' and 'lotus_flower' not in player['inventory']:
                print_slow("You try to lure the bull, but you have nothing to offer. The bull grows angry and charges!")
                time.sleep(1)
                player['current_location'] = 'bull_charge'
                continue # Skip the rest of the loop to go to the next iteration
            
            player['current_location'] = next_location
            clear_screen()
        else:
            print_slow("Invalid choice. Please choose again.")
            time.sleep(1)
            clear_screen()

    # After the loop, check the end state
    if player['current_location'] in win_states:
        final_room = rooms[player['current_location']]
        print("-" * 50)
        print_slow(final_room['description'])
        print("\n\nCongratulations! You have completed your quest and found Krishna's divine feather.")
    elif player['current_location'] in lose_states:
        final_room = rooms[player['current_location']]
        print("-" * 50)
        print_slow(final_room['description'])
        print("\n\nYour quest has ended. Better luck next time!")

    print_slow("\nThank you for playing!")

if __name__ == "__main__":
    play_game()
