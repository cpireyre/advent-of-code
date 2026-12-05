from itertools import batched,zip_longest
diff = lambda g: len({*g} - {'?'})
def f(xs):
    for n in range(1,len(xs)+1):
        # Alternatively: columns = [xs[i::n] for i in range(n)]
        columns = zip_longest(*batched(xs,n),fillvalue='?')
        if all(d <= 1 for d in map(diff,columns)): return n

stdin = open(0).read()
print(sum(map(f,stdin.split())),
      f(stdin.replace('\n','')))
