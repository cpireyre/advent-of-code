acc = 2026
for eq in map(str.split, open(0).read().splitlines()):
    cond = "if" not in eq or eval("".join(eq[-3:]))
    val  = eval("".join(eq[2:5]))
    acc  = val if cond else acc
print(acc)

def solve(expr,candidates):
    # return xs s.t.
    # for all x in xs, expr(x) in candidates
    res = set()
    for c in candidates:
        if "if" not in expr:
            res.add(c - int(expr[4]))
        else:

