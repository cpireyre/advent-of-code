from itertools import product

D = lambda r,c: abs(r) + abs(c)
xs = open(0).read().split(', ')
r,c,d = 0,0,0
dirs = [(0,1),(1,0),(0,-1),(-1,0)]
seen = set()
stop = False
for dir, *blocks in xs:
    d = (d + (dir == 'R') - (dir == 'L')) % 4
    m = int("".join(blocks))
    dr,dc = dirs[d]
    for _ in range(m):
        r += dr; c += dc
        if not stop and (r,c) in seen: print(D(r,c)); stop = True
        seen.add((r,c))

print(D(r,c))
