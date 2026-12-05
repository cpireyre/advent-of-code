from itertools import zip_longest
def f(xs):
    for n in range(1,len(xs)+1):
        q,r = divmod(len(xs),n)
        batched = [xs[i*n:(i+1)*n] for i in range(q + (r >= 1))]
        columns = zip_longest(*batched,fillvalue='?')
        diff = lambda g: len(set(g) - set('?'))
        if all(d <= 1 for d in map(diff,columns)): return n

stdin = open(0).read()
print(sum(map(f,stdin.split())),
      f(stdin.replace('\n','')))
