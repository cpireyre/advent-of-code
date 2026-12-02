from itertools import pairwise

distance = [
        [6, 1, 2, 3, 4, 5], # from red
        [5, 6, 1, 2, 3, 4], # from orange
        [4, 5, 6, 1, 2, 3], # from yellow
        [3, 4, 5, 6, 1, 2], # from green
        [2, 3, 4, 5, 6, 1], # from blue
        [1, 2, 3, 4, 5, 6] # from violet
        ]

def walk(p):
    return sum(distance[u][v] for u,v
               in pairwise(map("roygbv".index, 'r'+p)))

def rearrange(p):
    comp = {'r':6,'o':1,'y':2,'g':3,'b':4,'v':5}.get
    return "".join(sorted(p, key=comp, reverse=True))

p2 = lambda p: walk(rearrange(p))

input = open(0).read().strip()
print(walk(input), p2(input))
