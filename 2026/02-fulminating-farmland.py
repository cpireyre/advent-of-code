from itertools import pairwise
P = 'r' + open(0).read().strip()
D = [[6, 1, 2, 3, 4, 5],
     [5, 6, 1, 2, 3, 4],
     [4, 5, 6, 1, 2, 3],
     [3, 4, 5, 6, 1, 2],
     [2, 3, 4, 5, 6, 1],
     [1, 2, 3, 4, 5, 6]]

walk = lambda xs: sum(D[u][v] for u,v in pairwise(map("roygbv".index, xs)))
rank = lambda xs: "".join(sorted(xs, key="rvbgyo".index))
print(walk(P), walk(rank(P)))
