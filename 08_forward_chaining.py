def forward_chaining(rules, facts, goal):
    known_facts = set(facts)
    step = 1
    print("Initial Facts:", sorted(known_facts))
    print("Goal:", goal)
    while goal not in known_facts:
        added = False
        for premises, conclusion in rules:
            if conclusion not in known_facts and all(p in known_facts for p in premises):
                print(f"Step {step}: Rule {premises} -> {conclusion} triggered.")
                known_facts.add(conclusion)
                print("Updated Facts:", sorted(known_facts))
                step += 1
                added = True
                if conclusion == goal:
                    break
        if not added:
            print(f"Failure: Goal '{goal}' cannot be proven.")
            return False
    print(f"Success: Goal '{goal}' has been proven!")
    return True


rules_kb = [(["has_feathers", "lays_eggs"], "is_bird"),
            (["is_bird", "cannot_fly"], "is_penguin"),
            (["is_penguin"], "swims_well")]
forward_chaining(rules_kb, ["has_feathers", "lays_eggs", "cannot_fly"], "swims_well")
