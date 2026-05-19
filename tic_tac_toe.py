#!/usr/bin/env python3
"""Simple Tic-Tac-Toe game for two players."""


def print_board(board):
    """Print the current state of the board."""
    print("\n")
    for i, row in enumerate(board):
        print(" " + " | ".join(row))
        if i < len(board) - 1:
            print("-----------")
    print("\n")


def check_winner(board, player):
    """Check if the given player has won."""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False


def is_board_full(board):
    """Check if the board is full (draw)."""
    return all(cell != " " for row in board for cell in row)


def get_move(board, player):
    """Get a valid move from the player."""
    while True:
        try:
            row = int(input(f"Player {player}, enter row (1-3): ")) - 1
            col = int(input(f"Player {player}, enter column (1-3): ")) - 1
            
            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Invalid position! Please enter numbers between 1 and 3.")
                continue
            
            if board[row][col] != " ":
                print("That cell is already taken! Choose another.")
                continue
            
            return row, col
        except ValueError:
            print("Please enter valid numbers!")


def play_game():
    """Main game loop."""
    # Initialize empty 3x3 board
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("=" * 30)
    print("   Welcome to Tic-Tac-Toe!")
    print("=" * 30)
    print("Players take turns marking cells.")
    print("Player X goes first.")
    print("=" * 30)
    
    while True:
        print_board(board)
        
        # Get player's move
        row, col = get_move(board, current_player)
        board[row][col] = current_player
        
        # Check for winner
        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins! Congratulations!")
            break
        
        # Check for draw
        if is_board_full(board):
            print_board(board)
            print("It's a draw! 🤝")
            break
        
        # Switch players
        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break
