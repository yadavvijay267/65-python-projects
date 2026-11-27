"""Two-player console Tic Tac Toe."""


def display_board(board):
    print()
    for r in range(3):
        row = [board[r * 3 + c] if board[r * 3 + c] != ' ' else str(r * 3 + c + 1) for c in range(3)]
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if r < 2:
            print("---+---+---")
    print()


def check_winner(board, player):
    lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
             (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    return any(all(board[i] == player for i in line) for line in lines)


def is_tie(board):
    return ' ' not in board


def get_move(board, player):
    while True:
        raw = input(f"Player {player}, choose a position (1-9): ").strip()
        if not raw.isdigit():
            print("Please enter a number from 1 to 9.")
            continue
        pos = int(raw) - 1
        if not 0 <= pos <= 8:
            print("Position must be between 1 and 9.")
            continue
        if board[pos] != ' ':
            print("That position is already taken.")
            continue
        return pos


def play_game():
    board = [' '] * 9
    current = 'X'
    while True:
        display_board(board)
        board[get_move(board, current)] = current
        if check_winner(board, current):
            display_board(board)
            print(f"Player {current} wins!")
            return
        if is_tie(board):
            display_board(board)
            print("It's a tie!")
            return
        current = 'O' if current == 'X' else 'X'


def main():
    print("Welcome to Tic Tac Toe! Two players, X goes first.")
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
