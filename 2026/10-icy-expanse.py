from math import prod
from collections import deque
from itertools import product
import heapq
regions = open(0).read().split('\n\n')

p1,p2 = [],[]

def solve(region):
    G = region.splitlines()
    get = lambda r,c: G[r][c]
    R,C = len(G),len(G[0])
    robots,shelters,paths = set(),set(),set()
    for u in product(range(R),range(C)):
        match get(*u):
            case '.': paths.add(u)
            case '@': robots.add(u)
            case 'S': shelters.add(u)
    walkable = paths | shelters | robots
    neighbors = lambda r,c: {(r-1,c),(r,c+1),(r+1,c),(r,c-1)} & walkable

    def shortest_path(source):
        parent,Q = {source:None},deque([source])
        sink = None
        while Q:
            u = Q.popleft()
            if u in shelters:
                sink = u
                break
            for v in neighbors(*u):
                if v not in parent:
                    parent[v] = u
                    Q.append(v)
        res,u = [],sink
        while u != source:
            res.append(u); u = parent[u]
        return len(res)
    D = {u:shortest_path(u) for u in walkable}

    h = lambda xs: max(map(D.get, xs))
    Q = []
    robots = frozenset(robots)
    best_g = {robots: 0}
    heapq.heappush(Q, (h(robots), 0, robots))
    while Q:
        _,L,S = heapq.heappop(Q)
        if S in best_g and L>best_g[S]: continue
        if S == shelters:
            p2.append(L)
            break
        for r,c in [(1,0),(0,-1),(-1,0),(0,1)]:
            N = frozenset({(x+r,y+c) if (x+r,y+c) in walkable else (x,y) for x,y in S})
            if N not in best_g or L+1<best_g[N]:
                heapq.heappush(Q,(L+1+h(N),L+1,N))
                best_g[N] = L+1

    p1.append(sum(shortest_path(robot) for robot in robots))


for region in regions:
    solve(region)
print(prod(p1),prod(p2))
