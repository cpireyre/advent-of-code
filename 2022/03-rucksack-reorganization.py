from string import ascii_letters
from itertools import batched

P = (" " + ascii_letters).index
p1 = 0
xs = open(0).read().split()
for x in xs:
    c = set(x[:len(x)//2]) & set(x[len(x)//2:])
    c = c.pop()
    p1 += P(c)
print(p1)
ys = list(batched(xs, 3))
print(ys)
# kind of want to reduce with set intersection
p2 = 0
for a,b,c in ys:
    c = set(a) & set(b) & set(c)
    p2 += P(c.pop())
print(p2)
