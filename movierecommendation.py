import time, pandas as pd
from textblob import TextBlob
from colorama import init, Fore

init(autoreset=True)

try:
    df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print(Fore.RED + "Error: The file 'imdb_top_1000.csv' was not found.")
    raise SystemExit

genres = sorted({g.strip() for xs in df["Genre"].dropna().str.split(",") for g in xs})


def dots():
    """Prints ... with delay (AI thinking effect)."""
    for _ in range(3):
        print(Fore.YELLOW + ".", end="", flush=True)
        time.sleep(0.5)
    print()


def polarity(text):
    return TextBlob(str(text)).sentiment.polarity


def senti(p):
    return "Positive 😊" if p > 0 else "Negative 😞" if p < 0 else "Neutral 😐"


def recommend(genre, mood, rating=None, n=5):
    """AI-based: filter by genre and rating, then by overview sentiment."""
    d = df[df["Genre"].str.contains(genre, case=False, na=False)]
    if rating is not None:
        d = d[d["IMDB_Rating"] >= rating]

    results = []
    for _, movie in d.sample(frac=1).iterrows():
        if pd.isna(movie["Overview"]):
            continue
        if mood and polarity(movie["Overview"]) < 0:
            continue
        results.append(movie)
        if len(results) == n:
            break
    return results


def random_movie():
    """Random: one movie from the whole dataset."""
    return df.dropna(subset=["Overview"]).sample(1).iloc[0]


def show_movie(movie):
    p = polarity(movie["Overview"])
    print(Fore.CYAN + f"\n🎥 Title: {movie['Series_Title']}")
    print(f"🎭 Genre(s): {movie['Genre']}")
    print(f"📖 Overview: {movie['Overview']}")
    print(f"⭐ IMDB Rating: {movie['IMDB_Rating']}")
    print(f"🧠 Sentiment: {senti(p)} (Polarity: {p:.2f})")


def get_choice():
    while True:
        print(Fore.GREEN + "\n1. AI-based Recommendation\n2. Random Recommendation")
        choice = input(Fore.YELLOW + "Choose 1 or 2: ").strip()
        if choice in ("1", "2"):
            return choice
        print(Fore.RED + "Invalid choice. Try again.")


def get_genre():
    print(Fore.GREEN + "\nAvailable Genres:")
    for i, g in enumerate(genres, 1):
        print(Fore.CYAN + f"{i}. {g}")
    while True:
        x = input(Fore.YELLOW + "\nEnter genre number or name: ").strip()
        if x.isdigit() and 1 <= int(x) <= len(genres):
            return genres[int(x) - 1]
        for g in genres:
            if x.lower() == g.lower():
                return g
        print(Fore.RED + "Invalid input. Try again.")


def get_rating():
    while True:
        x = input(Fore.YELLOW + "Enter minimum IMDB rating (7.6-9.3) or 'skip': ").strip().lower()
        if x == "skip":
            return None
        try:
            r = float(x)
            if 7.6 <= r <= 9.3:
                return r
            print(Fore.RED + "Rating out of range. Try again.")
        except ValueError:
            print(Fore.RED + "Invalid input. Try again.")


def ai_recommendation(name):
    genre = get_genre()
    mood = input(Fore.YELLOW + "How do you feel today? (Describe your mood): ").strip()
    print(Fore.BLUE + "\nAnalyzing mood", end="", flush=True)
    dots()
    p = polarity(mood)
    print(Fore.GREEN + f"Your mood is {senti(p)} (Polarity: {p:.2f}).\n")
    rating = get_rating()
    print(Fore.BLUE + f"\nFinding movies for {name}", end="", flush=True)
    dots()
    movies = recommend(genre, mood, rating)
    if not movies:
        print(Fore.RED + "No suitable movie recommendations found.")
        return
    print(Fore.YELLOW + f"\n🍿 AI-Analyzed Movie Recommendations for {name}:")
    for movie in movies:
        show_movie(movie)


def main():
    print(Fore.BLUE + "🎥 Welcome to your Personal Movie Recommendation Assistant! 🎥\n")
    name = input(Fore.YELLOW + "What's your name? ").strip()
    print(Fore.GREEN + f"\nGreat to meet you, {name}!")

    while True:
        if get_choice() == "1":
            ai_recommendation(name)
        else:
            print(Fore.YELLOW + f"\n🎲 Random pick for {name}:")
            show_movie(random_movie())

        while True:
            again = input(Fore.YELLOW + "\nWould you like another recommendation? (yes/no): ").strip().lower()
            if again in ("yes", "no"):
                break
            print(Fore.RED + "Invalid choice. Try again.")
        if again == "no":
            print(Fore.GREEN + f"\nEnjoy your movie picks, {name}! 🎬🍿\n")
            break


if __name__ == "__main__":
    main()