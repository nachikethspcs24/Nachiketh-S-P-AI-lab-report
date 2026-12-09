import re


def is_variable(term):
    return isinstance(term, str) and term[0].islower()


def parse(expr):
    tokens = re.findall(r'\w+|[(),]', expr)

    def helper(i):
        name = tokens[i]
        i += 1
        if i == len(tokens) or tokens[i] != "(":
            return name, i
        args = []
        i += 1
        while tokens[i] != ")":
            arg, i = helper(i)
            args.append(arg)
            if tokens[i] == ",":
                i += 1
        return (name, *args), i + 1

    return helper(0)[0]


def substitute(term, theta):
    if is_variable(term) and term in theta:
        return substitute(theta[term], theta)
    if isinstance(term, tuple):
        return (term[0], *(substitute(arg, theta) for arg in term[1:]))
    return term


def occurs_check(var, term):
    return var == term or (isinstance(term, tuple)
                           and any(occurs_check(var, arg) for arg in term[1:]))


def unify(x, y, theta):
    x, y = substitute(x, theta), substitute(y, theta)
    if x == y:
        return True
    if is_variable(x):
        if occurs_check(x, y):
            return False
        theta[x] = y
        return True
    if is_variable(y):
        return unify(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        return all(unify(a, b, theta) for a, b in zip(x[1:], y[1:]))
    return False


def format_term(term):
    if isinstance(term, tuple):
        return f"{term[0]}({', '.join(format_term(a) for a in term[1:])})"
    return term


def get_substitution_set(expr1, expr2):
    theta = {}
    if not unify(parse(expr1), parse(expr2), theta):
        return "Unification Failed"
    return {k: format_term(substitute(v, theta)) for k, v in theta.items()}


if __name__ == "__main__":
    e1, e2 = "P(x, John)", "P(Mary, y)"
    print("Expression 1:", e1)
    print("Expression 2:", e2)
    print("Substitution Set:", get_substitution_set(e1, e2))
