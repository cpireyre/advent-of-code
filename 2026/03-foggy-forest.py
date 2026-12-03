from aoc import extract
from itertools import permutations
stdin,p1,p2 = open(0).read().split(),0,0
G = extract(stdin, lambda c: c == '#')
for (ar,ac),(br,bc) in permutations(G,2):
    dr,dc = ar-br,ac-bc
    x,y = (ar+dc,ac-dr),(br+dc,bc-dr)
    sq = x in G and y in G
    p2 += sq; p1 += sq and not dr*dc
print(p1//4,p2//4)
