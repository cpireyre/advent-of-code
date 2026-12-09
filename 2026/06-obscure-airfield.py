from itertools import combinations, product
from collections import defaultdict,deque
G = defaultdict(set)
for L in open(0).read().splitlines():
    u,*vs = eval(L.replace("-",","))
    for v in vs: G[u].add(v); G[v].add(u)

W = {*G.keys()}
print(len(W))
def shortest_paths(start,end):
    S,Q,K = {start},deque([start]),deque()
    dist = 0
    while not S >= end:
        while Q:
            u = Q.popleft()
            K += G[u] - S; S |= G[u]
        dist += 1
        K,Q = Q,K
    return dist
p1 = min(G.keys(), key=lambda u: shortest_paths(u,W))
# corners = [p for p in G if len(G[p]) < 3]
# for u,v in combinations(corners + [p1,2026], 2):
#     dist = shortest_paths(u,{v})
#     print(u,v,dist)

L = [(47,30),(29,59),(56,35)]
manhattan = lambda u,v: abs(u[0] - v[0]) + abs(u[1] - v[1])
D = [shortest_paths(2026,{u}) for u in [1,2,3]]
print(D)
