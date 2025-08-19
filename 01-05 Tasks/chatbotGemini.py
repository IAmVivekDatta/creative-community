# Define the NPC's predefined responses in a dictionary.
# Keys are common player questions (converted to lowercase for easier matching),
# and values are the NPC's corresponding answers.
npc_responses = {
    "who are you": "I am Elara, the ancient guardian of this forgotten grove.",
    "what do i do next": "Your quest is to find the three lost relics hidden within the Whispering Woods.",
    "where are the relics": "The relics are protected by ancient magic. Seek out the wise old owl; he may guide you.",
    "tell me a story": "Long ago, this grove was vibrant with life, until a shadow fell upon it. Only a true hero can restore its light.",
    "thank you": "You are most welcome, adventurer. May your path be clear.",
    "hello": "Greetings, traveler. What brings you to this sacred place?",
    "hi": "Greetings, traveler. What brings you to this sacred place?",
    "how are you": "I am as I always am, bound to this grove. And you?",
    "what is this place": "This is the Heartwood Grove, a place of ancient power and forgotten secrets.",
    "exit": "Farewell, brave soul. May your journey be filled with courage and discovery.",
    "bye": "Farewell, brave soul. May your journey be filled with courage and discovery."
}

def npc_chat():
    """
    Simulates a continuous conversation with an NPC chatbot.
    The NPC responds based on predefined questions and provides a default
    response for unrecognized input. The conversation ends when the player
    types 'exit' or 'bye'.
    """
    print("NPC: Greetings, traveler. I am Elara. What do you wish to know?")
    print("(Type 'exit' or 'bye' to end the conversation.)")

    while True:
        # Get input from the player, convert to lowercase, and remove leading/trailing whitespace.
        player_message = input("You: ").lower().strip()

        # Check if the player's message is a predefined exit command.
        if player_message in ["exit", "bye"]:
            print("NPC: " + npc_responses["bye"])
            break # Exit the conversation loop

        # Check if the player's message (or a part of it) matches any of the
        # predefined questions in the npc_responses dictionary.
        # This simple approach checks for exact matches of the entire input.
        if player_message in npc_responses:
            print("NPC: " + npc_responses[player_message])
        else:
            # If no exact match is found, provide a default response.
            print("NPC: I'm not sure I understand. Could you rephrase that?")

# Start the NPC chat simulation
if __name__ == "__main__":
    npc_chat()
