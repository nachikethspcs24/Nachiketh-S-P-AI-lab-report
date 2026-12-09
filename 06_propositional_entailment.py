from itertools import product

models = []
print("i) FULL TRUTH TABLE")
print("P     Q     R     | Q->P  P->~Q  Q v R | KB")
for p, q, r in product([True, False], repeat=3):
    a, b, c = (not q or p), (not p or not q), (q or r)
    kb = a and b and c
    print(f"{p!s:5} {q!s:5} {r!s:5} | {a!s:5} {b!s:6} {c!s:5} | {kb}")
    if kb:
        models.append((p, q, r))

queries = [("R", lambda p, q, r: r),
           ("R -> P", lambda p, q, r: not r or p),
           ("Q -> R", lambda p, q, r: not q or r)]
for name, query in queries:
    print(f"\nEvaluation table for {name}")
    print("P     Q     R     | KB   | Query")
    for p, q, r in models:
        print(f"{p!s:5} {q!s:5} {r!s:5} | True | {query(p, q, r)}")
    print(f"Conclusion: Does KB entail {name}? -> {all(query(*m) for m in models)}")
