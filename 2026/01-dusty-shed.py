from collections import Counter
from math import prod
ns = [n for n,_ in Counter(map(int, open(0).read().split())).most_common()]
print(prod(ns[:3]), prod(ns[-3:]))
