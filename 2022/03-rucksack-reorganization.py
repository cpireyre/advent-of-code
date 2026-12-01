from string import ascii_letters
P = (" " + ascii_letters).index
p1 = 0
for xs in open(0).read().split():
    c = set(xs[:len(xs)//2]) & set(xs[len(xs)//2:])
    c = c.pop()
    p1 += P(c)
print(p1)
