from itertools import combinations


def negate(literal):
    return literal[1:] if literal.startswith("~") else "~" + literal


def resolve(ci, cj):
    for literal in ci:
        opposite = negate(literal)
        if opposite in cj:
            yield (ci - {literal}) | (cj - {opposite})


def resolution(kb, goal):
    clauses = {frozenset(c) for c in kb}
    clauses.add(frozenset([negate(goal)]))
    print("Initial clauses (including negated goal):", clauses)
    step = 1
    while frozenset() not in clauses:
        new_clauses = set()
        for ci, cj in combinations(clauses, 2):
            for res in resolve(ci, cj):
                if res not in clauses and res not in new_clauses:
                    print(f"Step {step}: Resolve {set(ci)} and {set(cj)} => {set(res)}")
                    step += 1
                    new_clauses.add(res)
        if not new_clauses:
            print(f"Goal '{goal}' cannot be proven.")
            return False
        clauses.update(new_clauses)
    print(f"Empty clause derived! Goal '{goal}' is PROVEN.")
    return True


knowledge_base = [{"~P", "Q"}, {"~Q", "R"}, {"P"}]
resolution(knowledge_base, "R")
