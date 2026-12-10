from collections import deque
from itertools import product
from math import inf
import heapq

# Precompute all scores
# Reveals the furthest robot
# A* heuristic

add     = lambda u,v: (u[0]+v[0],u[1]+v[1])
dirs    = [(-1,0),(1,0),(0,-1),(0,1)]
p1      = 1
p2      = 1
regions = open(0).read().split('\n\n')

def solve(region):
    global p1, p2

    input = region.splitlines()
    get   = lambda r,c: input[r][c]
    R,C   = len(input),len(input[0])

    paths    = set()
    robots   = set()
    shelters = set()

    for u in product(range(R),range(C)):
        match get(*u):
            case '.': paths.add(u)
            case '@': robots.add(u)
            case 'S': shelters.add(u)
    G      = paths | shelters | robots
    # freeze to use as dict key later
    robots = frozenset(robots)

    # Compute distance oracle D with BFS
    D         = dict.fromkeys(shelters,0)
    Q         = deque(shelters)
    neighbors = lambda u: {add(u,d) for d in dirs} & G
    while Q:
        u = Q.popleft()
        for v in neighbors(u):
            if v not in D: D[v] = D[u] + 1; Q.append(v)
    p1 *= sum(map(D.get, robots))

    # A* implementation below
    # Heuristic: distance of furthest robot.
    # Admissible because the output sequence
    # will have to cover at least that much

    S      = robots
    best   = {S: 0}
    h      = lambda xs: max(map(D.get, xs))
    Q      = [(h(S), 0, S)]
    move   = lambda u,d: w if (w := add(u,d)) in G else u
    while S != shelters:
        _,L,S = heapq.heappop(Q)
        if L > best[S]: continue
        for d in dirs:
            N = frozenset(move(u,d) for u in S)
            if L+1 < best.get(N, inf):
                heapq.heappush(Q, (L+1+h(N), L+1, N))
                best[N] = L+1
    p2 *= L

for region in regions: solve(region)
print(p1,p2)
