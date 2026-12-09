import random


def conflicts(board):
    total = 0
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                total += 1
    return total


def display(board):
    for col in board:
        print(" ".join("Q" if j == col else "." for j in range(len(board))))


n = int(input("Enter number of queens: "))
if n < 1 or n in (2, 3):
    raise SystemExit("No solution for this board size.")
while True:
    board = [random.randrange(n) for _ in range(n)]
    score = conflicts(board)
    print(f"Starting with {score} conflicts.")
    while score:
        best = score
        for row in range(n):
            original = board[row]
            for col in range(n):
                board[row] = col
                candidate = conflicts(board)
                if candidate < best:
                    best, best_row, best_col = candidate, row, col
            board[row] = original
        if best == score:
            break
        board[best_row] = best_col
        score = best
        print(f"Moving queen in row {best_row} to column {best_col} (Conflicts left: {score})")
        display(board)
    if score == 0:
        print("SOLUTION:")
        display(board)
        break
