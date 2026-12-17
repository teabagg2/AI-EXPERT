import random
from collections import Counter

MOVES = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
COUNTER = {loser: winner for winner, loser in BEATS.items()}
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}


def ai_choice(history):
    """Predict the player's next move and return the move that beats it."""
    # Stay unpredictable at the start, and 20% of the time after that
    if len(history) < 3 or random.random() < 0.2:
        return random.choice(MOVES)

    # Strategy 1: what did the player usually do after their last move?
    last = history[-1]
    followers = [history[i + 1] for i in range(len(history) - 1)
                 if history[i] == last]

    # Strategy 2: otherwise, use their most common move overall
    predicted = Counter(followers or history).most_common(1)[0][0]
    return COUNTER[predicted]


def winner(player, ai):
    if player == ai:
        return "tie"
    return "player" if BEATS[player] == ai else "ai"


def play():
    history = []
    score = {"player": 0, "ai": 0, "tie": 0}
    print("Rock Paper Scissors vs AI")
    print("Type r, p or s (or the full word). Type q to quit.")

    while True:
        move = input("\nYour move: ").strip().lower()
        if move in ("q", "quit"):
            break
        move = SHORTCUTS.get(move, move)
        if move not in MOVES:
            print("Invalid move, try again.")
            continue

        ai = ai_choice(history)  # AI decides before seeing this move
        history.append(move)
        result = winner(move, ai)
        score[result] += 1

        print(f"You: {move} | AI: {ai}")
        print({"player": "You win!", "ai": "AI wins!", "tie": "It's a tie!"}[result])
        print(f"Score - You: {score['player']}  AI: {score['ai']}  "
              f"Ties: {score['tie']}")

    print(f"\nFinal score - You: {score['player']}  AI: {score['ai']}  "
          f"Ties: {score['tie']}")


if __name__ == "__main__":
    play()