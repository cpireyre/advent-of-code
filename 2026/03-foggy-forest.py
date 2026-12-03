from aoc import extract
from itertools import product
stdin = open(0).read().split()
D = len(stdin) # we know the input is itself square
G = extract(stdin, lambda c: c == '#')
p1 = 0
for i,j in product(range(0,D),range(0,D)):
    p1 += sum(((i  ,j  ) in G and
               (i+n,j  ) in G and
               (i  ,j+n) in G and
               (i+n,j+n) in G) for n in range(1,D))
print(p1)
