

def main():
    player_name = "Mr Vivek"
    quest_item = "Krishna's leg brass"
    responses = {
        "who are you?": "I am Narada, the wise sage and guide in your quest to find Krishna's leg brass.",
        "what is my quest?": f"You must find the sacred {quest_item} hidden in the temple.",
        "where do i start?": "Begin your journey at the Yamuna riverbank, where Krishna once played his flute.",
        "who is krishna?": "Krishna is the divine cowherd, the eighth avatar of Vishnu, known for his wisdom and mischief.",
        "what is the leg brass?": "It is a sacred ornament worn by Krishna, lost in the temple's depths.",
        "how do i find the leg brass?": "You must answer questions and solve riddles about Krishna's life and teachings.",
        "what is the color of krishna's skin?": "Krishna's skin is often described as dark blue, like a rain-filled cloud.",
        "who are krishna's parents?": "Vasudeva and Devaki are Krishna's parents.",
        "where was krishna born?": "Krishna was born in a prison cell in Mathura.",
        "who was krishna's foster mother?": "Yashoda was Krishna's loving foster mother in Gokul.",
        "what is krishna's favorite instrument?": "The flute is Krishna's favorite instrument.",
        "who is krishna's closest friend?": "Sudama is known as Krishna's childhood friend.",
        "who is radha?": "Radha is Krishna's beloved and his greatest devotee.",
        "what is the bhagavad gita?": "The Bhagavad Gita is a sacred dialogue between Krishna and Arjuna on the battlefield of Kurukshetra.",
        "what did krishna lift to protect villagers?": "Krishna lifted the Govardhan hill to protect villagers from torrential rain.",
        "who tried to kill baby krishna?": "The evil king Kamsa tried to kill baby Krishna.",
        "what is krishna's favorite food?": "Makhan (butter) is Krishna's favorite food.",
        "who are the gopis?": "The gopis are the cowherd maidens devoted to Krishna in Vrindavan.",
        "what festival celebrates krishna's birth?": "Janmashtami celebrates the birth of Krishna.",
        "what is the peacock feather's significance?": "Krishna wears a peacock feather in his crown, symbolizing beauty and grace.",
        "help": "Try asking about Krishna's life, his friends, his favorite things, or your quest. For example: Who is Krishna? What is my quest? Who is Radha? Where was Krishna born?",
        "bye": "May Krishna's blessings be with you, adventurer!"
    }
    sample_questions = [
        "Who are you?", "What is my quest?", "Where do I start?", "Who is Krishna?", "What is the leg brass?",
        "How do I find the leg brass?", "What is the color of Krishna's skin?", "Who are Krishna's parents?",
        "Where was Krishna born?", "Who was Krishna's foster mother?", "What is Krishna's favorite instrument?",
        "Who is Krishna's closest friend?", "Who is Radha?", "What is the Bhagavad Gita?",
        "What did Krishna lift to protect villagers?", "Who tried to kill baby Krishna?", "What is Krishna's favorite food?",
        "Who are the gopis?", "What festival celebrates Krishna's birth?", "What is the peacock feather's significance?"
    ]
    print(f"NPC: Welcome, {player_name}, to the Krishna Adventure!")
    print(f"NPC: Your quest is to find {quest_item}.")
    print("NPC: You can ask me things like:")
    for q in sample_questions:
        print(f"  - {q}")
    print("Type 'help' for suggestions or 'bye' to exit.")
    found_item = False
    questions_answered = 0
    while True:
        user_input = input("you: ").strip().lower()
        if user_input in responses:
            print(f"NPC: {responses[user_input]}")
            if user_input == "bye":
                break
            if not found_item and user_input in [
                "what is my quest?", "how do i find the leg brass?", "what is the leg brass?",
                "where do i start?", "who is krishna?", "what is the color of krishna's skin?",
                "who are krishna's parents?", "where was krishna born?", "who was krishna's foster mother?",
                "what is krishna's favorite instrument?", "who is krishna's closest friend?", "who is radha?",
                "what is the bhagavad gita?", "what did krishna lift to protect villagers?", "who tried to kill baby krishna?",
                "what is krishna's favorite food?", "who are the gopis?", "what festival celebrates krishna's birth?",
                "what is the peacock feather's significance?"
            ]:
                questions_answered += 1
                if questions_answered >= 10 and not found_item:
                    print(f"NPC: You have proven your devotion and knowledge! You discover {quest_item} hidden beneath a sacred tree.")
                    found_item = True
        else:
            print("NPC: I don't understand. Try asking something else or type 'help'.")

if __name__ == "__main__":
    main()
