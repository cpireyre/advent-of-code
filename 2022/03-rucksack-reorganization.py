from string import ascii_letters
from itertools import batched

P = (" " + ascii_letters).index
common = lambda g: P(set.intersection(*map(set,g)).pop())
xs = open(0).read().split()
print(sum(common(batched(x, len(x)//2)) for x in xs),
      sum(map(common, (batched(xs, 3)))))
