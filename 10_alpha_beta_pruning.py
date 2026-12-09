def alphabeta(node, name, depth, alpha, beta, is_max, indent=""):
    if isinstance(node, int):
        print(f"{indent}Leaf {name}: returns {node}")
        return node
    role = "MAX" if is_max else "MIN"
    value = float("-inf") if is_max else float("inf")
    print(f"{indent}{role} Node {name} (alpha={alpha}, beta={beta})")
    for i, (child_name, child) in enumerate(node.items()):
        score = alphabeta(child, child_name, depth - 1, alpha, beta, not is_max, indent + "  ")
        if is_max:
            value = max(value, score)
            alpha = max(alpha, value)
        else:
            value = min(value, score)
            beta = min(beta, value)
        print(f"{indent}{role} {name} updated: val={value}, alpha={alpha}, beta={beta}")
        if alpha >= beta:
            remaining = list(node)[i + 1:]
            if remaining:
                cutoff = "BETA" if is_max else "ALPHA"
                print(f"{indent}{cutoff} CUTOFF at {name}! Pruned branches: {remaining}")
            break
    return value


game_tree = {
    "B": {"D": {"H": 3, "I": 5}, "E": {"J": 6, "K": 9}},
    "C": {"F": {"L": 1, "M": 2}, "G": {"N": 0, "O": -1}},
}
print("Starting Alpha-Beta Pruning Trace:")
score = alphabeta(game_tree, "A", 3, float("-inf"), float("inf"), True)
print("Optimal Value at Root A:", score)
