from heapq import nlargest
xs = [sum(map(int, L.split())) for L in open(0).read().split("\n\n")]
print(max(xs), sum(nlargest(3,xs)))
