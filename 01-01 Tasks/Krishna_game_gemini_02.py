import time
import os

def print_slow(text, delay=0.03):
    """Prints text character by character for a cinematic effect."""
    for character in text:
        print(character, end='', flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    """Clears the console for better readability."""
    os.system('cls' if os.name == 'nt' else 'clear')

# --- ASCII Art for the Game ---
TITLE_ART = r"""
__     ___           _      _   _            _  __    _            _           _              
\ \   / (_)_   _____| | __ | |_| |__   ___  | |/ /__ | | __ _  ___| |__   __ _| | ___ __ ___ 
 \ \ / /| \ \ / / _ \ |/ / | __| '_ \ / _ \ | ' // _` | |/ _` |/ __| '_ \ / _` | |/ _ \' __| 
  \ V / | |\ V /  __/   <  | |_| | | |  __/ | . \ (_| | | (_| | (__| | | | (_| | |  __/ |   
   \_/  |_| \_/ \___|_|\_\  \__|_| |_|\___| |_|\_\__,_|_|\__,_|\___|_| |_|\__,_|_|\___|_|   
                                                                                                                                                                                    
GAME:
krishna game and the adventure of the temple of kalachakra Yantra
"""

KRISHNA_GUIDE = r"""
              __
            /  )\
           /  /  )
         .' .'  (
         ( . )  )
        ' /   '.(
      .'  /    ' )
    .'   /     .'
    (   (     )
    |`--'(   (
    (  `--'  )
    `-.____.-'
    (  _  )
    ' ' `
     ' '
"""

ASURA_GATEKEEPER = r"""
        ,----.
       (  O O )
      / '----' \
     (    `-'   )
      `-'  `-'`
        | |  |
        | |  |
       /  \  \
      /  .-'   )
      `-' `--'
"""

# The main game dictionary, defining all locations and events
rooms = {
    'forest_entrance': {
        'description': "You stand at the entrance of a dense, enchanted forest. The air hums with a silent power. The path splits into two, one leading towards a serene river, the other towards an ancient, crumbling stone path.",
        'choices': {
            '1': ('Follow the river path', 'river_path'),
            '2': ('Take the stone path', 'stone_path')
        }
    },
    'river_path': {
        'description': "You follow the gentle river. A wise Sage Narada sits by the bank, playing a veena. He looks up, a knowing smile on his face.",
        'choices': {
            '1': ('Listen to Sage Narada\'s wisdom', 'narada_wisdom'),
            '2': ('Politely pass by and continue', 'forest_path_deeper')
        }
    },
    'stone_path': {
        'description': "The stone path is overgrown, but you sense a faint celestial energy. You find a series of stone tablets with a strange riddle inscribed on them. The path is blocked until you solve it.",
        'choices': {
            '1': ('Attempt to solve the riddle', 'riddle_start'),
            '2': ('Turn back to the forest entrance', 'forest_entrance')
        }
    },
    'narada_wisdom': {
        'description': "Sage Narada speaks of the **three gunas**—Sattva, Rajas, and Tamas—and how they shape the world. He says, 'The path forward requires not just strength, but the right balance of these qualities.' Your Devotion and Wisdom increase slightly.",
        'choices': {
            '1': ('Thank the sage and continue', 'forest_path_deeper')
        }
    },
    'riddle_start': {
        'description': "The riddle reads: 'I am not created by Deva, nor destroyed by Asura. I am the cycle of all things, yet I have no end. What am I? (Type your answer below)', 'A. Kalachakra, B. Maya, C. Karma'",
        'choices': {
            '1': ('Answer with option A', 'riddle_win'),
            '2': ('Answer with option B', 'riddle_lose'),
            '3': ('Answer with option C', 'riddle_lose')
        }
    },
    'riddle_win': {
        'description': "A chime echoes through the forest. The stone tablets glow, and the path ahead clears. You feel a surge of Wisdom, having understood the nature of time.",
        'choices': {
            '1': ('Enter the temple grounds', 'temple_gate')
        }
    },
    'riddle_lose': {
        'description': "The tablets remain silent. A thick mist rolls in, and you are forced to retreat. Your attempt has failed.",
        'choices': {
            '1': ('Turn back to the forest entrance', 'stone_path') # Player can try again
        }
    },
    'forest_path_deeper': {
        'description': "You journey deeper, the sounds of Vrindavan fading behind you. A divine voice whispers in your mind, 'The path to the Yantra is guarded. You must be prepared.' You find a small, glowing mace on the ground.",
        'choices': {
            '1': ('Equip the mace', 'temple_gate')
        }
    },
    'temple_gate': {
        'description': "Before you stands the grand gate of the Temple of Kalachakra. An imposing Asura Gatekeeper blocks the entrance, his eyes burning like embers. He challenges you to a trial of strength or wisdom.",
        'choices': {
            '1': ('Challenge the Asura to a trial of strength', 'asura_strength'),
            '2': ('Challenge the Asura to a trial of wisdom', 'asura_wisdom')
        }
    },
    'asura_strength': {
        'description': "The Asura laughs. 'Show me your power!' You must prove your might. This path requires a high Strength stat.",
        'choices': {
            '1': ('Fight the Asura', 'final_confrontation')
        }
    },
    'asura_wisdom': {
        'description': "The Asura scoffs. 'Let us see if your mind is as strong as your body!' You must prove your spiritual intelligence. This path requires a high Wisdom stat.",
        'choices': {
            '1': ('Debate with the Asura', 'final_confrontation')
        }
    },
    'final_confrontation': {
        'description': "This is the final test. Your stats will determine the outcome...",
        'choices': {} # The game logic will handle this state.
    },
    'win': {
        'description': "You successfully overcome the Asura and enter the heart of the temple. The Kalachakra Yantra rests on a pedestal, its intricate patterns pulsating with cosmic energy. You retrieve it, and time is saved! A voice from the heavens says, 'Well done, devotee.'",
        'choices': {}
    },
    'lose': {
        'description': "Your efforts are not enough. The Asura's power overwhelms you, and you are cast out of the temple. The Yantra remains lost, and the world is in peril...",
        'choices': {}
    }
}

win_states = ['win']
lose_states = ['lose']

def play_game():
    """The main function to run the game."""
    clear_screen()
    print_slow(TITLE_ART, delay=0.002)
    time.sleep(2)
    print_slow("\nWelcome, seeker, to the quest for the Temple of Kalachakra. Lord Krishna will guide you.")
    time.sleep(1)
    
    # Player stats and inventory
    player = {
        'current_location': 'forest_entrance',
        'devotion': 5,
        'strength': 5,
        'wisdom': 5,
        'inventory': []
    }

    # Main game loop
    while player['current_location'] not in win_states and player['current_location'] not in lose_states:
        current_room = rooms[player['current_location']]
        
        clear_screen()
        
        # Display player stats and location description
        print("-" * 50)
        print(f"Location: {player['current_location'].replace('_', ' ').title()}")
        print(f"Devotion: {player['devotion']} | Strength: {player['strength']} | Wisdom: {player['wisdom']}")
        print("-" * 50)
        print_slow(current_room['description'])

        # --- Game Logic and Stat Changes ---
        # This section handles special events and stat changes based on the current location.
        if player['current_location'] == 'narada_wisdom':
            player['devotion'] += 2
            player['wisdom'] += 2
        elif player['current_location'] == 'riddle_win':
            player['wisdom'] += 3
        elif player['current_location'] == 'forest_path_deeper':
            if 'mace' not in player['inventory']:
                player['inventory'].append('mace')
                print_slow("\nYou found a Mace and added it to your inventory! Your strength has increased slightly.")
                player['strength'] += 1
                
        # --- Handle the final confrontation based on stats ---
        if player['current_location'] == 'final_confrontation':
            print_slow("\nThe Asura's challenge begins...")
            time.sleep(1)
            
            # Outcome for strength path
            if 'asura_strength' in rooms[player['current_location']]['choices']:
                print_slow(ASURA_GATEKEEPER)
                print_slow("You engage the Asura in a fierce battle. Your strength is put to the ultimate test.")
                if player['strength'] > 7:
                    print_slow("Your immense strength and the mace you carry are too much for the Asura. He is defeated!")
                    player['current_location'] = 'win'
                else:
                    print_slow("The Asura is too powerful for you. You are defeated.")
                    player['current_location'] = 'lose'
            
            # Outcome for wisdom path
            elif 'asura_wisdom' in rooms[player['current_location']]['choices']:
                print_slow(ASURA_GATEKEEPER)
                print_slow("You engage the Asura in a philosophical debate, challenging his beliefs with your wisdom.")
                if player['wisdom'] > 7:
                    print_slow("Your profound wisdom and devotion shine through, and the Asura is enlightened. He bows before you and steps aside.")
                    player['current_location'] = 'win'
                else:
                    print_slow("The Asura's logic is too complex, and his arguments overpower your mind. You are defeated.")
                    player['current_location'] = 'lose'
            
            time.sleep(2)
            continue # Exit the loop for this turn to show the outcome

        # --- Display choices ---
        print("\nWhat do you do?")
        for key, value in current_room['choices'].items():
            print(f"  [{key}] {value[0]}")

        choice = input("\nEnter your choice: ").strip()

        # Handle user choice
        if choice in current_room['choices']:
            next_location = current_room['choices'][choice][1]
            
            # Special check for Asura confrontation
            if next_location == 'asura_strength':
                if 'mace' in player['inventory']:
                    player['current_location'] = 'final_confrontation'
                    rooms[player['current_location']]['choices'] = {'asura_strength': ('', '')}
                else:
                    print_slow("You face the Asura unarmed. He laughs and easily overpowers you. You have lost...")
                    player['current_location'] = 'lose'
            elif next_location == 'asura_wisdom':
                player['current_location'] = 'final_confrontation'
                rooms[player['current_location']]['choices'] = {'asura_wisdom': ('', '')}
            else:
                player['current_location'] = next_location
            
        else:
            print_slow("Invalid choice. Please choose again.")
            time.sleep(1)
    
    # After the loop, display the final message
    clear_screen()
    print("-" * 50)
    final_room = rooms[player['current_location']]
    print_slow(final_room['description'])
    print("-" * 50)

    if player['current_location'] in win_states:
        print_slow("\nCongratulations! You have completed your divine quest.")
    elif player['current_location'] in lose_states:
        print_slow("\nYour journey has ended.")

    print_slow("\nThank you for playing!")
    time.sleep(3)

if __name__ == "__main__":
    play_game()

