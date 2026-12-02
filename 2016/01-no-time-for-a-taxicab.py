D     = lambda r,c: abs(r) + abs(c)
dirs  = [(0,1),(1,0),(0,-1),(-1,0)]
r,c,d = 0,0,0
S,p2  = {(0,0)},None

for t, *m in open(0).read().split(', '):
    n = int("".join(m))
    d = (d + (t == 'R') - (t == 'L')) % 4
    dr,dc = dirs[d]
    for _ in range(n):
        r += dr; c += dc
        p2 = p2 or (r,c) in S and (r,c)
        S.add((r,c))

print(D(r,c),D(*p2))
