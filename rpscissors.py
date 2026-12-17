import random

# Define the possible moves
moves = ["rock", "paper", "scissors"]

# Each move beats the move listed here
beats = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}


# AI randomly selects a move
def ai_move():
    return random.choice(moves)


# Determine the winner
def determine_winner(player, ai):
    if player == ai:
        return "tie"
    elif beats[player] == ai:
        return "player"
    else:
        return "ai"


# Main game
def play_game():
    player_score = 0
    ai_score = 0

    print("ROCK PAPER SCISSORS WITH AI")
    print("Choose rock, paper or scissors.")

    while True:
        player = input("\nEnter your move: ").strip().lower()

        # Validate player input
        if player not in moves:
            print("Invalid input. Please try again.")
            continue

        ai = ai_move()
        result = determine_winner(player, ai)

        print("Your move:", player)
        print("AI move:", ai)

        # Update scores
        if result == "player":
            player_score += 1
            print("You win this round!")
        elif result == "ai":
            ai_score += 1
            print("AI wins this round!")
        else:
            print("It's a tie!")

        print(f"Score - Player: {player_score} | AI: {ai_score}")

        # Ask whether to continue
        again = input("Play again? (yes/no): ").strip().lower()
        while again not in ["yes", "no"]:
            again = input("Please enter yes or no: ").strip().lower()

        if again == "no":
            break

    print("\n--- Final Score ---")
    print("Player:", player_score)
    print("AI:", ai_score)
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()