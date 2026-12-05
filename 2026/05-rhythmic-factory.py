F = [
      lambda n: n*7,
      lambda n: n*9,
      lambda n: n//2,
      lambda n: n//10,
      lambda n: n*10+5,
      lambda n: n*10+9,
      lambda n: int(str(oct(n))[2:]),
      lambda n: int(str(n).replace('0','1')),
      lambda n: int(str(n).replace('1','9'))
    ]

p1,p2 = {0},{0}
for _ in range(3): p1 |= {f(n) for f in F for n in p1}

Q = list(p2)
while Q:
    n = Q.pop()
    for k in {f(n) if f(n) < 10000 else n for f in F}:
        if k not in p2: Q.append(k)
        p2.add(k)

print(sum(p1),sum(p2))
