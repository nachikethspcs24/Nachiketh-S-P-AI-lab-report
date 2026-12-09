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


def depth_limited_dfs(state, goal, limit, visited, path):
    if state == goal:
        return path
    if limit == 0:
        return None
    visited.add(state)
    for neighbor in get_neighbors(state):
        if neighbor not in visited:
            result = depth_limited_dfs(neighbor, goal, limit - 1, visited, path + [neighbor])
            if result is not None:
                return result
    visited.remove(state)
    return None


start = read_state("Enter initial state (0 for blank): ")
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
if parity(start) != parity(goal):
    raise SystemExit("No solution found.")
depth = 0
while True:
    print("Searching at depth:", depth)
    solution = depth_limited_dfs(start, goal, depth, set(), [start])
    if solution is not None:
        print("Number of moves:", len(solution) - 1)
        for i, state in enumerate(solution):
            print(f"Step {i}:", state[:3], state[3:6], state[6:])
        break
    depth += 1
