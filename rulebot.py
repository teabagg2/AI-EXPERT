
import re
import random
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from colorama import Fore, Style, init

init(autoreset=True)

HISTORY_FILE = "travelbot_history.json"
conversation_history = []

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

weather_data = {
    "montego bay": "Sunny, 29°C",
    "kingston": "Partly cloudy, 30°C",
    "bali": "Warm and humid, 28°C",
    "maldives": "Sunny, 30°C",
    "london": "Cloudy, 12°C",
    "tokyo": "Clear skies, 18°C",
    "paris": "Light rain, 15°C",
    "new york": "Partly cloudy, 20°C"
}

news = {
    "general": [
        "Tourism continues to support economic growth worldwide.",
        "Countries are investing in sustainable travel and tourism.",
        "New international travel destinations are attracting visitors."
    ],
    "technology": [
        "Artificial intelligence continues to transform the technology industry.",
        "New innovations are improving digital communication.",
        "Technology companies are investing in cybersecurity."
    ],
    "sports": [
        "International sporting competitions continue to attract global audiences.",
        "Football remains one of the world's most popular sports.",
        "Young athletes are receiving increased opportunities worldwide."
    ]
}

timezones = {
    "kingston": "America/Jamaica",
    "london": "Europe/London",
    "tokyo": "Asia/Tokyo",
    "new york": "America/New_York",
    "paris": "Europe/Paris",
    "dubai": "Asia/Dubai",
    "sydney": "Australia/Sydney"
}


def normalize_input(text):
    text = text.strip().lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text)


def matches(text, keywords):
    return any(
        re.search(r"\b" + re.escape(word) + r"\b", text)
        for word in keywords
    )


def load_history():
    global conversation_history

    try:
        with open(HISTORY_FILE, "r") as file:
            conversation_history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        conversation_history = []


def save_history():
    with open(HISTORY_FILE, "w") as file:
        json.dump(conversation_history, file, indent=4)


def recommend():
    categories = {
        "beach": "beaches",
        "beaches": "beaches",
        "mountain": "mountains",
        "mountains": "mountains",
        "city": "cities",
        "cities": "cities"
    }

    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")

    while True:
        preference = normalize_input(input(Fore.YELLOW + "You: "))

        if preference in ["exit", "bye"]:
            return "Goodbye! Safe travels!"

        category = categories.get(preference)

        if category:
            break

        print(Fore.RED + "TravelBot: Please choose beaches, mountains, or cities.")

    while True:
        suggestion = random.choice(destinations[category])

        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")

        answer = normalize_input(input(Fore.YELLOW + "You: "))

        if answer in ["yes", "yeah", "yep", "sure"]:
            return f"Awesome! Enjoy {suggestion}!"

        elif answer in ["no", "nope", "not really"]:
            print(Fore.CYAN + "TravelBot: Let's try another destination.")

        elif answer in ["exit", "bye"]:
            return "Goodbye! Safe travels!"

        else:
            print(Fore.RED + "TravelBot: Please answer yes or no.")


def packing_tips():
    print(Fore.CYAN + "TravelBot: Where are you travelling to?")
    location = input(Fore.YELLOW + "You: ")

    print(Fore.CYAN + "TravelBot: How many days will you be staying?")
    days = input(Fore.YELLOW + "You: ")

    if not days.isdigit() or int(days) <= 0:
        return "Please enter a valid number of days."

    return (
        f"Packing tips for {days} days in {location}:\n"
        "- Pack versatile clothes.\n"
        "- Bring chargers and adapters.\n"
        "- Check the weather forecast.\n"
        "- Pack toiletries and personal essentials.\n"
        "- Keep important travel documents safe."
    )


def tell_joke():
    return random.choice(jokes)


def show_weather(message):
    for city, weather in weather_data.items():
        if re.search(r"\b" + re.escape(city) + r"\b", message):
            return f"Weather in {city.title()}: {weather}"

    return (
        "I don't have weather information for that location. "
        "Try Montego Bay, Kingston, Bali, London or Tokyo."
    )


def show_news(message):
    if matches(message, ["technology", "tech"]):
        category = "technology"

    elif matches(message, ["sports", "sport", "football"]):
        category = "sports"

    else:
        category = "general"

    headlines = "\n".join(
        f"{index}. {headline}"
        for index, headline in enumerate(news[category], 1)
    )

    return f"{category.title()} News:\n{headlines}"


def show_time(message):
    for city, timezone in timezones.items():
        if re.search(r"\b" + re.escape(city) + r"\b", message):
            current_time = datetime.now(
                ZoneInfo(timezone)
            ).strftime("%A, %B %d, %Y - %I:%M:%S %p")

            return f"The current time in {city.title()} is {current_time}."

    return (
        "Please specify a supported city: Kingston, London, "
        "Tokyo, New York, Paris, Dubai or Sydney."
    )


def show_memory():
    if not conversation_history:
        return "I don't have any previous conversations saved yet."

    history = "\n".join(
        f"You: {entry['user']}\nTravelBot: {entry['bot']}"
        for entry in conversation_history[-10:]
    )

    return "Here is your recent conversation history:\n" + history


def show_help():
    return (
        "\nHere are the things I can do:\n"
        "- Suggest travel destinations (recommendation)\n"
        "- Offer packing tips (packing)\n"
        "- Tell a joke (joke)\n"
        "- Provide weather information (weather)\n"
        "- Share news updates (news)\n"
        "- Show local time in different cities (time)\n"
        "- Recall previous conversations (memory)\n"
        "- Display this help menu (help)\n"
        "- End the conversation (exit or bye)\n"
    )


def process_message(user_input):
    message = normalize_input(user_input)

    if matches(message, ["exit", "bye", "goodbye", "quit"]):
        return "Safe travels! Goodbye!", True

    elif matches(message, ["hello", "hi", "hey", "greetings"]):
        return "Hello! Welcome back. Where would you like to travel?", False

    elif matches(message, ["recommend", "recommendation", "suggest", "destination"]):
        return recommend(), False

    elif matches(message, ["packing", "pack", "luggage"]):
        return packing_tips(), False

    elif matches(message, ["joke", "funny", "laugh"]):
        return tell_joke(), False

    elif matches(message, ["weather", "temperature", "forecast"]):
        return show_weather(message), False

    elif matches(message, ["news", "headlines", "updates"]):
        return show_news(message), False

    elif matches(message, ["time", "clock"]):
        return show_time(message), False

    elif matches(message, ["memory", "history", "remember"]):
        return show_memory(), False

    elif matches(message, ["help", "commands"]):
        return show_help(), False

    else:
        return "Sorry, I didn't understand that. Could you rephrase?", False


def chat():
    load_history()

    print(Fore.CYAN + "\n===================================")
    print(Fore.CYAN + "       WELCOME TO TRAVELBOT")
    print(Fore.CYAN + "===================================\n")

    print(Fore.CYAN + "TravelBot: Hello! I'm TravelBot.")

    name = input(Fore.YELLOW + "Your name? ")

    print(Fore.GREEN + f"TravelBot: Nice to meet you, {name}!")

    print(Fore.MAGENTA + show_help())

    while True:
        user_input = input(Fore.YELLOW + f"\n{name}: ")

        if not user_input.strip():
            print(Fore.RED + "TravelBot: Please enter something.")
            continue

        response, should_exit = process_message(user_input)

        print(Fore.GREEN + f"TravelBot: {response}")

        conversation_history.append({
            "user": user_input,
            "bot": response,
            "timestamp": datetime.now().isoformat()
        })

        save_history()

        if should_exit:
            break


if __name__ == "__main__":
    chat()
