def get_neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            other = r * 3 + c
            board = list(state)
            board[blank], board[other] = board[other], board[blank]
            yield tuple(board)


def read_state(prompt):
    state = tuple(map(int, input(prompt).split()))
    if sorted(state) != list(range(9)):
        raise SystemExit("Enter each number from 0 to 8 once.")
    return state


def parity(state):
    return sum(a > b for i, a in enumerate(state)
               for b in state[i + 1:] if a and b) % 2


start = read_state("Enter initial state (0 for blank): ")
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
stack = [start]
visited = set()
while stack:
    state = stack.pop()
    if state in visited:
        continue
    if state == goal:
        print("Solution found!")
        print("State:", state)
        print("States expanded:", len(visited))
        break
    visited.add(state)
    stack.extend(s for s in get_neighbors(state) if s not in visited)
else:
    print("No solution found.")
