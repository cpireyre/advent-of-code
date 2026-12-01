from aoc import merge_intervals
p1 = p2 = 0
for L in open(0).read().split():
    A,B = L.split(',')
    xs,ys = list(eval(A.replace('-',','))), list(eval(B.replace('-',',')))
    p1 += ((ys[1] >= xs[1] and ys[0] <= xs[0])
        or (xs[1] >= ys[1] and xs[0] <= ys[0]))
    zs = [xs,ys]
    ms = merge_intervals(zs)
    # want to do something like p1 += xs in ms or ys in ms
    p2 += len(zs) > len(ms)
print(p1,p2)
