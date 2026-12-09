import math
import random


def conflicts(board):
    total = 0
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                total += 1
    return total


def display(board):
    for row in range(8):
        print(" ".join("Q" if col == row else "." for col in board))


board = [random.randrange(8) for _ in range(8)]
temperature = 100.0
step = 1
print("Initial Board:")
display(board)
while temperature > 0.01 and conflicts(board):
    neighbor = board.copy()
    col = random.randrange(8)
    neighbor[col] = random.choice([r for r in range(8) if r != board[col]])
    old, new = conflicts(board), conflicts(neighbor)
    delta = new - old
    print("Iteration:", step, "Temperature:", round(temperature, 2))
    print("Neighbour Board:")
    display(neighbor)
    print("Old conflicts:", old, "New conflicts:", new, "Delta E:", delta)
    if delta <= 0 or random.random() < math.exp(-delta / temperature):
        board = neighbor
        print("Result: ACCEPTED")
    else:
        print("Result: REJECTED")
    temperature *= 0.90
    step += 1
print("Solution found!" if conflicts(board) == 0 else "Solution not found.")
print("Final conflicts:", conflicts(board))
display(board)
