from aoc import extract
from itertools import product, combinations
stdin = open(0).read().split()
D = len(stdin) # we know the input is itself square
G = extract(stdin, lambda c: c == '#')
p1 = p2 = 0
dist = lambda a,b: a**2 + b**2
for (ar,ac),(br,bc) in combinations(G, 2):
    dc = abs(ac - bc)
    dr = abs(ar - br)
    p1 += ac == bc and (ar,ac+dr) in G and (br,bc+dr) in G
    p2 += ((ar < br and ac > bc) or (ar > br and ac < bc)) and ((ar+dc,ac+dr) in G and (br+dc,bc+dr) in G)
print(p1,p1+p2)
