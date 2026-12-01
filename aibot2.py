print("Hello! I'm your Enhanced Chatbot.")
name = input("What's your name? ").strip().title()
if name == "":
    name = "friend"
print(f"Nice to meet you, {name}!")

hobbies = []

while True:
    # Mood branches
    mood = input(f"{name}, how are you feeling today? (good / bad / neutral): ").strip().lower()

    if mood == "good":
        print("That's great to hear! Let's keep the good vibes going.")
    elif mood == "bad":
        print("I'm sorry you're having a rough day. I hope chatting helps a little.")
    elif mood == "neutral":
        print("Okay, a steady day is fine. Let's see if we can make it more interesting.")
    else:
        print("I didn't quite catch that, but I'm happy to chat anyway.")

    # Follow-up questions
    hobby = input("What's a hobby or favourite activity of yours? ").strip()
    if hobby != "":
        hobbies.append(hobby)
        print(f"{hobby.capitalize()} sounds fun!")
        if mood == "bad":
            print("Doing something you enjoy, like that, can really lift your mood.")
        elif mood == "good":
            print("You should do more of it while you're feeling great!")

    time_spent = input("How often do you get to do it? (daily / weekly / rarely): ").strip().lower()
    if time_spent == "daily":
        print("Wow, that's dedication!")
    elif time_spent == "weekly":
        print("A weekly routine is a great habit.")
    elif time_spent == "rarely":
        print("Maybe try to make a little more time for it.")
    else:
        print("Whatever works for you!")

    # Continue or exit loop
    again = input("Would you like to keep chatting? (yes / no): ").strip().lower()
    if again != "yes":
        break
    print()

# Personalized farewell
if hobbies:
    print(f"Goodbye, {name}! Enjoy {' and '.join(hobbies)}. Take care!")
else:
    print(f"Goodbye, {name}! Take care!")