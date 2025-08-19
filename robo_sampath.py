import time
import random

def slow_print(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.01)
    print("\n")

def auto_choice(options):
    # Automatically pick a random option
    return random.choice(options)

# Intro
def intro():
    print(r"""
    █████╗ ██████╗  █████╗ ███╗   ██╗ ██████╗ ███████╗███████╗
   ██╔══██╗██╔══██╗██╔══██╗████╗  ██║██╔════╝ ██╔════╝██╔════╝
   ███████║██████╔╝███████║██╔██╗ ██║██║  ███╗█████╗  █████╗  
   ██╔══██║██╔═══╝ ██╔══██║██║╚██╗██║██║   ██║██╔══╝  ██╔══╝  
   ██║  ██║██║     ██║  ██║██║ ╚████║╚██████╔╝███████╗███████╗
   ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝╚══════╝
    
    Welcome to "Shaurya: Chronicles of the Lost Shakti"
    You are Veer, a legendary warrior of the Vijayanagara Empire,
    chosen to retrieve the seven lost relics of ancient Shakti from 
    seven sacred places.
    """)
    time.sleep(2)
    return "stage1"

# Stage 1: Rishi's Grove
def stage1():
    slow_print("🌿 You enter Rishi Agnivesh’s Grove, filled with whispers of ancient chants.")
    slow_print("He warns: 'To awaken Shakti, defeat the shadow-beast Varjrak!'")
    choice = auto_choice(['fight', 'flee'])
    slow_print(f"Veer chooses to {choice}.")
    if choice == 'fight':
        slow_print("💥 After a fierce duel, Veer defeats Varjrak. The first relic glows in your hand.")
        return "stage2"
    else:
        slow_print("You cannot flee destiny. A mystic force drags you back.")
        return "stage1"

# Stage 2: Caves of Chandrakanta
def stage2():
    slow_print("⛰ In the moonlit caves, you meet Princess Chandrakanta, trapped by illusions.")
    choice = auto_choice(['solve riddle', 'attack the mirror'])
    slow_print(f"Veer chooses to {choice}.")
    if choice == 'solve riddle':
        slow_print("🧠 The illusion breaks! The princess hands over the second relic.")
        return "stage3"
    else:
        slow_print("The mirror explodes, but you’re wounded. Try again.")
        return "stage2"

# Stage 3: Vana of Vyaghra
def stage3():
    slow_print("🌲 The forest growls. A tiger-headed guardian blocks your path.")
    slow_print("Sage Rudra appears: 'Tame the guardian through courage.'")
    choice = auto_choice(['show courage', 'draw sword'])
    slow_print(f"Veer chooses to {choice}.")
    if choice == 'show courage':
        slow_print("🐯 The beast bows. You ride it deeper and find the third relic.")
        return "stage4"
    else:
        slow_print("You are thrown back by a spiritual force.")
        return "stage3"

# Stage 4: Temple of Jaladevi
def stage4():
    slow_print("💧 Atop a misty hill lies a floating water temple guarded by Jaladevi.")
    choice = auto_choice(['offer prayer', 'challenge her'])
    slow_print(f"Veer chooses to {choice}.")
    if choice == 'offer prayer':
        slow_print("🌊 Pleased, Jaladevi reveals the fourth relic in a lotus.")
        return "stage5"
    else:
        slow_print("She engulfs you in a whirlpool. Try again.")
        return "stage4"

# Stage 5: Ruins of Mahavarta
def stage5():
    slow_print("🏛 In a ruined battlefield, echoes of war cry out.")
    slow_print("Yodha Arjun, a spirit warrior, tests your skill.")
    choice = auto_choice(['duel', 'seek wisdom'])
    slow_print(f"Veer chooses to {choice}.")
    if choice == 'duel':
        slow_print("⚔ After a mighty clash, Veer stands tall. The fifth relic is yours.")
        return "stage6"
    else:
        slow_print("Arjun says: 'Wisdom comes after war.' You must fight.")
        return "stage5"

# Stage 6: Ashram of Kalpataru
def stage6():
    slow_print("🌳 The ancient wish-granting tree offers truth and illusion.")
    slow_print("Sage Bharadwaj offers a boon, but one is cursed.")
    choice = auto_choice(['choose left boon', 'choose right boon'])
    slow_print(f"Veer chooses to {choice}.")
    if 'left' in choice:
        slow_print("✨ Truth empowers you. The sixth relic levitates to you.")
        return "stage7"
    else:
        slow_print("💀 Illusion fades your vision. The test restarts.")
        return "stage6"

# Stage 7: Shakti’s Chamber
def stage7():
    slow_print("🕉 You stand at the final gate. Shakti herself appears in divine form.")
    slow_print("She asks: 'What is the greatest power of all?'")
    choice = auto_choice(['compassion', 'strength', 'loyalty'])
    slow_print(f"Veer answers: {choice}.")
    if choice == 'compassion':
        slow_print("🌺 Shakti smiles. 'You are worthy, Veer.' All relics fuse into one divine force.")
        return "victory"
    else:
        slow_print("Shakti waits. That is not the answer yet.")
        return "stage7"

# Victory
def victory():
    slow_print("🏆 Veer becomes the Guardian of Shakti, protector of realms.")
    slow_print("✨ THE END ✨")
    return None

# Game stages map
stages = {
    "intro": intro,
    "stage1": stage1,
    "stage2": stage2,
    "stage3": stage3,
    "stage4": stage4,
    "stage5": stage5,
    "stage6": stage6,
    "stage7": stage7,
    "victory": victory
}

# Game Start
current_stage = "intro"
while current_stage:
    current_stage = stages[current_stage]()