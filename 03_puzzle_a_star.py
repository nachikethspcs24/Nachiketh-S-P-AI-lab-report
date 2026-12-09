import heapq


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


initial = read_state("Enter initial state (0 for blank): ")
goal = read_state("Enter goal state (0 for blank): ")


def heuristic(state):
    return sum(tile != 0 and tile != target for tile, target in zip(state, goal))


if parity(initial) != parity(goal):
    raise SystemExit("No solution found.")
queue = [(heuristic(initial), 0, initial)]
g_cost = {initial: 0}
step = 0
while queue:
    f, g, state = heapq.heappop(queue)
    if g != g_cost[state]:
        continue
    print("Step", step)
    for i in (0, 3, 6):
        print(*state[i:i + 3])
    print("g(n) =", g, "h(n) =", heuristic(state), "f(n) =", f)
    if state == goal:
        print("Total moves =", g)
        break
    step += 1
    for neighbor in get_neighbors(state):
        cost = g + 1
        if cost < g_cost.get(neighbor, float("inf")):
            g_cost[neighbor] = cost
            heapq.heappush(queue, (cost + heuristic(neighbor), cost, neighbor))
