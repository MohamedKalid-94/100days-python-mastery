# Day 53 - Tic-Tac-Toe Game
# Concept: Review Project - a classic 2-player console game, combining
# nested lists (Day07), functions (Day06/12), loops (Day05), and
# conditionals (Day04) into a complete, playable game with win-checking logic.

# --- The board is a list of 9 elements, representing positions 1-9 ---
# Using a flat list with helper functions is simpler than a nested 2D list
# here, though a 3x3 nested list (Day07-style) is an equally valid approach.
board = [" " for _ in range(9)]


def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def print_position_guide():
    print("Positions are numbered like this:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")


# --- All possible winning combinations, as index triplets ---
WINNING_COMBINATIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
    [0, 4, 8], [2, 4, 6],              # diagonals
]


def check_winner():
    for combo in WINNING_COMBINATIONS:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]   # returns "X" or "O", whichever won
    return None


def is_board_full():
    return " " not in board


def get_player_move(current_player):
    while True:
        try:
            position = int(input(f"Player {current_player}, choose a position (1-9): "))
        except ValueError:
            print("Please enter a number between 1 and 9.")
            continue

        if position < 1 or position > 9:
            print("Position must be between 1 and 9.")
            continue

        index = position - 1   # converting 1-9 input to a 0-8 list index

        if board[index] != " ":
            print("That position is already taken. Choose another.")
            continue

        return index


def play_game():
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print_position_guide()
    print_board()

    while True:
        index = get_player_move(current_player)
        board[index] = current_player

        print_board()

        winner = check_winner()
        if winner:
            print(f"Player {winner} wins!")
            break

        if is_board_full():
            print("It's a draw!")
            break

        # --- Switching turns between X and O ---
        current_player = "O" if current_player == "X" else "X"


# ============================================================
# Main game loop - allows playing multiple rounds
# ============================================================
while True:
    play_game()

    again = input("\nPlay again? (y/n): ")
    if again.lower() != "y":
        print("Thanks for playing!")
        break

    # --- Resetting the board for a new round ---
    board = [" " for _ in range(9)]