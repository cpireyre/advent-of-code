from pprint import pprint
from functools import cache
from collections import defaultdict
L = open(0).read().splitlines()
M = defaultdict(list)
for l in L:
    loc,_,*xs = l.split(' ')
    M[loc] = xs

# @cache
def resolve(loc):
    m = M[loc]
    if m[0] == 'at':
        return eval(m[1])
    elif m[0] == 'between':
        A = resolve(m[1]); B = resolve(m[3])
        return ((A[0] + B[0])/2,(A[1]+B[1])/2)
    else: # +x,-y from Z
        o,Z = eval(m[0]),resolve(m[2])
        return ((Z[0]+o[0],Z[1]+o[1]))

print(resolve("SHOVEL"))
