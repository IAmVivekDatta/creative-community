# Define possible player questions and NPC answers
responses = {
    "who are you?": "I'm the gatekeeper of the lost temple.",
    "what do i do next?": "You should find the ancient key hidden in the forest.",
    "where am i?": "You are at the entrance of the lost temple.",
    "help": "You can ask me things like 'Who are you?', 'What do I do next?', or 'Where am I?'.",
    "tell me about the temple": "The lost temple holds many secrets and treasures but is protected by ancient magic.",
    "how do i open the gate?": "To open the gate, you must find and place three sacred gems on the altar.",
    "where can i find the gems?": "The gems are hidden in the forest, cave, and mountain nearby.",
    "is it dangerous inside?": "Yes, the temple is full of traps and monsters. Be prepared!",
    "who built the temple?": "It was built centuries ago by a forgotten civilization of sorcerers.",
    "can you help me?": "I can offer advice, but you must face the challenges yourself.",
    "what monsters will i face?": "Beware of stone golems, shadow wraiths, and giant spiders.",
    "how do i defeat the golem?": "The golem's weak spot is the glowing crystal on its chest.",
    "where is the forest?": "Head east from here to reach the forest.",
    "are there any allies?": "You might find help in the nearby village to the west.",
    "what happens if i fail?": "If you fail, the temple seals itself and you must start over.",
    "can i get weapons here?": "Some weapons lie scattered in the forest; check carefully.",
    "how do i solve the puzzles?": "Pay close attention to the ancient inscriptions on the walls.",
    "what is the legend of the temple?": "It is said the temple holds the power to grant immortality to the worthy.",
    "any tips for surviving?": "Keep your health potions ready and avoid unnecessary fights.",
    "what is the sacred altar?": "It's a stone platform in the temple's inner chamber where you place the gems.",
    "how do i use potions?": "You can drink potions anytime by selecting them in your inventory.",
    "can i save my progress?": "Unfortunately, the temple’s magic prevents saving until you reach the inner sanctum.",
    "goodbye": "May fortune favor you, adventurer!"
}

print("Talk to the NPC! (type 'goodbye' to exit)")

while True:
    # Take user input, normalize to lowercase for matching
    user_input = input("You: ").strip().lower()

    # Respond based on the input or default reply if unknown
    if user_input in responses:
        print(f"NPC: {responses[user_input]}")
        if user_input == "goodbye":
            break
    else:
        print("NPC: I don't understand that. Try asking something else.")

