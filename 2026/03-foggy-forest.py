from aoc import extract
from itertools import combinations
I  = open(0).read().split()
G  = extract(I, '#'.__eq__)
p1 = p2 = 0
for (c,d),(a,b) in combinations(sorted(G),2):
    x,y = a-c,b-d
    sq  = y>0 and {(a+y,b-x),(c+y,d-x)} <= G
    p1 += sq and not x; p2 += sq
print(p1,p2)
