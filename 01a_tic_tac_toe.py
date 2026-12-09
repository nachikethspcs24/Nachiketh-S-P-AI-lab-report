board = [" "] * 9


def print_board():
    rows = [" | ".join(board[i:i + 3]) for i in (0, 3, 6)]
    print("\n---+---+---\n".join(rows))


def check_winner(player):
    wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
            (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    return any(board[a] == board[b] == board[c] == player for a, b, c in wins)


def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if " " not in board:
        return 0
    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if is_maximizing else "X"
            scores.append(minimax(not is_maximizing))
            board[i] = " "
    return max(scores) if is_maximizing else min(scores)


def computer_move():
    best_score = -float("inf")
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score, best_move = score, i
    board[best_move] = "O"


def player_move():
    while True:
        try:
            move = int(input("Choose a position (1-9): ")) - 1
            if move not in range(9):
                print("Please choose a number from 1 to 9.")
            elif board[move] != " ":
                print("That position is already taken.")
            else:
                board[move] = "X"
                return
        except ValueError:
            print("Please enter a number.")


if __name__ == "__main__":
    for turn in range(9):
        print_board()
        if turn % 2 == 0:
            player_move()
        else:
            computer_move()
            print("Computer chose a position.")
        if check_winner("X") or check_winner("O"):
            print_board()
            print("You win!" if check_winner("X") else "Computer wins!")
            break
    else:
        print_board()
        print("It's a draw!")
