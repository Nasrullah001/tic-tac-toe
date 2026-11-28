
# ==========================================
# TIC-TAC-TOE GAME
# Assignment 2 - Python Project
# ==========================================


def display_board(board):
    """Display the Tic-Tac-Toe board."""

    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def get_player_move(board, player):
    """Get a valid position from the current player."""

    while True:
        try:
            position = int(
                input(f"Player {player}, choose a position (1-9): ")
            )

            # Check if position is between 1 and 9
            if position < 1 or position > 9:
                print("Invalid input! Choose a number between 1 and 9.")
                continue

            # Convert position to list index
            index = position - 1

            # Check whether the position is occupied
            if board[index] == "X" or board[index] == "O":
                print("Spot taken, try again.")
                continue

            return index

        except ValueError:
            print("Invalid input! Please enter a number.")


def check_winner(board, player):
    """Check whether the current player has won."""

    winning_combinations = [

        # Rows
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        # Columns
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        # Diagonals
        [0, 4, 8],
        [2, 4, 6]

    ]

    for combination in winning_combinations:

        if (
            board[combination[0]] == player
            and board[combination[1]] == player
            and board[combination[2]] == player
        ):
            return True

    return False


def check_draw(board):
    """Check whether the board is full."""

    for position in board:
        if position != "X" and position != "O":
            return False

    return True


def play_game():
    """Run one complete game of Tic-Tac-Toe."""

    # Create an empty board with positions 1-9
    board = [str(number) for number in range(1, 10)]

    current_player = "X"

    print("\n================================")
    print("       TIC-TAC-TOE GAME")
    print("================================")

    print("\nPlayer 1: X")
    print("Player 2: O")

    display_board(board)

    while True:

        # Get the current player's move
        position = get_player_move(board, current_player)

        # Update the board
        board[position] = current_player

        # Display updated board
        display_board(board)

        # Check for a winner
        if check_winner(board, current_player):
            if current_player == "X":
                print("Congratulations! Player 1 (X) wins!")
            else:
                print("Congratulations! Player 2 (O) wins!")

            break

        # Check for a draw
        if check_draw(board):
            print("It's a DRAW! Nobody wins.")
            break

        # Switch players
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


def ask_play_again():
    """Ask whether players want another game."""

    while True:

        answer = input("\nDo you want to play again? Yes/No: ").strip().lower()

        if answer in ["yes", "y"]:
            return True

        elif answer in ["no", "n"]:
            return False

        else:
            print("Invalid response! Please enter Yes or No.")


def main():
    """Main function that controls the game."""

    print("Welcome to the Tic-Tac-Toe Game!")

    while True:

        play_game()

        if not ask_play_again():
            print("\nThank you for playing Tic-Tac-Toe!")
            print("Goodbye!")
            break


# Start the game
if __name__ == "__main__":
    main()
