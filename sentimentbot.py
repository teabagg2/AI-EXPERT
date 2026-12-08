
import time
import random
from textblob import TextBlob
from colorama import Fore, Style, init

init(autoreset=True)

username = ""
conversation_history = []

sentiment_counts = {
    "positive": 0,
    "negative": 0,
    "neutral": 0
}


def show_processing_animation():
    messages = [
        "Accessing sentiment database",
        "Scanning message patterns",
        "Analyzing emotional signals",
        "Calculating polarity score"
    ]

    print(Fore.CYAN + "\n[SPY SYSTEM] Initializing analysis...")

    for message in messages:
        print(Fore.YELLOW + message, end="")

        for _ in range(3):
            time.sleep(0.2)
            print(Fore.CYAN + ".", end="", flush=True)

        print(Fore.GREEN + " COMPLETE")


def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "positive"
        color = Fore.GREEN

    elif polarity < 0:
        sentiment = "negative"
        color = Fore.RED

    else:
        sentiment = "neutral"
        color = Fore.YELLOW

    if abs(polarity) >= 0.6:
        strength = "Strong"
    elif abs(polarity) >= 0.2:
        strength = "Moderate"
    elif polarity != 0:
        strength = "Mild"
    else:
        strength = "Neutral"

    sentiment_counts[sentiment] += 1

    print(Fore.CYAN + "\n========== ANALYSIS REPORT ==========")
    print(color + f"Sentiment: {sentiment.upper()}")
    print(Fore.WHITE + f"Polarity Score: {polarity:.2f}")
    print(color + f"Sentiment Strength: {strength}")
    print(Fore.CYAN + "=====================================")

    conversation_history.append({
        "message": text,
        "sentiment": sentiment,
        "polarity": polarity,
        "strength": strength
    })

    return sentiment, polarity


def display_summary():
    total = sum(sentiment_counts.values())

    print(Fore.CYAN + "\n========== MISSION SUMMARY ==========")
    print(Fore.WHITE + f"Total Messages Analyzed: {total}")
    print(Fore.GREEN + f"Positive Messages: {sentiment_counts['positive']}")
    print(Fore.RED + f"Negative Messages: {sentiment_counts['negative']}")
    print(Fore.YELLOW + f"Neutral Messages: {sentiment_counts['neutral']}")
    print(Fore.CYAN + "=====================================")


def display_history():
    if not conversation_history:
        print(Fore.YELLOW + "No previous messages found.")
        return

    print(Fore.CYAN + "\n========== MISSION HISTORY ==========")

    for index, entry in enumerate(conversation_history, 1):
        print(Fore.WHITE + f"\nMessage {index}: {entry['message']}")
        print(Fore.CYAN + f"Sentiment: {entry['sentiment'].upper()}")
        print(Fore.WHITE + f"Polarity: {entry['polarity']:.2f}")
        print(Fore.WHITE + f"Strength: {entry['strength']}")

    print(Fore.CYAN + "\n=====================================")


def reset_data():
    conversation_history.clear()

    for sentiment in sentiment_counts:
        sentiment_counts[sentiment] = 0

    print(Fore.GREEN + "All conversation history and sentiment data have been reset.")


def show_help():
    print(Fore.CYAN + "\n========== AVAILABLE COMMANDS ==========")
    print(Fore.GREEN + "summary  - Display sentiment statistics")
    print(Fore.GREEN + "reset    - Clear all stored data")
    print(Fore.GREEN + "history  - View previous messages")
    print(Fore.GREEN + "help     - Display available commands")
    print(Fore.GREEN + "exit     - End the chatbot and generate a report")
    print(Fore.CYAN + "========================================")


def execute_command(command):
    command = command.strip().lower()

    if command == "summary":
        display_summary()

    elif command == "reset":
        reset_data()

    elif command == "history":
        display_history()

    elif command == "help":
        show_help()

    else:
        return False

    return True


def get_valid_name():
    while True:
        name = input(Fore.YELLOW + "Enter your name: ").strip()

        if name and all(part.isalpha() for part in name.split()):
            return name

        print(Fore.RED + "Invalid name. Please use alphabetic characters only.")


def generate_final_report():
    total = sum(sentiment_counts.values())

    report = (
        "\n========== FINAL MISSION REPORT ==========\n"
        f"Agent Name: {username}\n"
        f"Total Messages Analyzed: {total}\n"
        f"Positive Messages: {sentiment_counts['positive']}\n"
        f"Negative Messages: {sentiment_counts['negative']}\n"
        f"Neutral Messages: {sentiment_counts['neutral']}\n"
        "==========================================\n"
    )

    print(Fore.CYAN + report)

    filename = f"{username.replace(' ', '_')}_sentiment_analysis.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)

    print(Fore.GREEN + f"Mission report successfully saved as {filename}")


def chatbot():
    global username

    print(Fore.CYAN + "\n========================================")
    print(Fore.CYAN + "       SENTIMENT SPY: MISSION REPORT")
    print(Fore.CYAN + "========================================")

    print(Fore.GREEN + "\nWelcome, Agent!")
    username = get_valid_name()

    print(Fore.GREEN + f"\nWelcome aboard, Agent {username}!")
    print(Fore.CYAN + "Your mission is to analyze incoming messages.")
    print(Fore.YELLOW + "Type a sentence to analyze its sentiment.")
    print(Fore.YELLOW + "Type 'help' to view available commands.")

    while True:
        user_input = input(Fore.WHITE + f"\nAgent {username}: ").strip()

        if not user_input:
            print(Fore.RED + "Please enter a message.")
            continue

        if user_input.lower() == "exit":
            print(Fore.CYAN + "\nEnding mission...")
            generate_final_report()
            print(Fore.GREEN + "Thank you for using Sentiment Spy. Goodbye, Agent!")
            break

        if execute_command(user_input):
            continue

        show_processing_animation()
        analyze_sentiment(user_input)


if __name__ == "__main__":
    chatbot()
