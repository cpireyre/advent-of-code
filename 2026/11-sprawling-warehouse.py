acc = 2026
for eq in map(str.split, open(0).read().splitlines()):
    cond = eval("".join(eq[-3:]))
    val  = eval("".join(eq[2:5]))
    acc  = val if cond else acc
print(acc)
