from pprint import pprint
from itertools import product
from collections import defaultdict,deque
G = defaultdict(set)
for L in open(0).read().splitlines():
    u,*vs = map(int,L.replace("-",",").split(','))
    G[u] |= {*vs}
    for v in vs: G[v] |= {u}
# pprint(G)
def shortest_paths(start):
    S = {start}
    Q = deque([start])
    dist = 0
    while S != {*G.keys()}:
        K = deque()
        while Q:
            u = Q.popleft()
            for v in G[u]:
                if v not in S: S.add(v); K.append(v)
        dist += 1
        Q = K
    return dist
# p1 = sorted(G.keys(), key=shortest_paths)
# print(p1[0])

# p2 = 7
# L1,L2,L3 = (11,20),(10,22),(12,20)
p2 = 2026
L1,L2,L3 = (47,30),(29,59),(56,35)

Q = deque([p2])
d = d1 = d2 = d3 = 0
S = {p2}
while not {1,2,3} <= S:
    K = deque()
    d += 1
    while Q:
        u = Q.popleft()
        for v in G[u]:
            if v not in S: S.add(v); K.append(v)
            if v == 1: d1 = d
            if v == 2: d2 = d
            if v == 3: d3 = d
    Q = K

print(d1,d2,d3)

manhattan = lambda A,B: abs(A[0] - B[0]) + abs(A[1] - B[1])
# for me
for u in product(range(100),range(100)):
    if manhattan(L1,u) == d1 and manhattan(L2,u) == d2 and manhattan(L3,u) == d3:
        print(u)
