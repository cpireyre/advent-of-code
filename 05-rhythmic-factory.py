# [*9] [bksp] [oct] [/2] [9] [0->1] [*7] [5] [1->9]
buttons = [
        lambda n: n*9,
        lambda n: n//10,
        lambda n: int(str(oct(n))[2:]),
        lambda n: n//2,
        lambda n: n*10+9,
        lambda n: int(str(n).replace('0','1')),
        lambda n: n*7,
        lambda n: n*10+5,
        lambda n: int(str(n).replace('1','9'))
        ]

# [9] [*9] [/2] [1->9] [oct] [bksp]
# buttons = [
#         lambda n: n*9,
#         lambda n: n//10,
#         lambda n: int(str(oct(n))[2:]),
#         lambda n: n//2,
#         lambda n: n*10+9,
#         lambda n: int(str(n).replace('1','9'))
#         ]
p1,p2 = {0},{0}
Q = list(p1)
i = 0
while i < 3:
    K = {f(n) for f in buttons for n in Q}
    Q = list(K)
    p1 |= K
    i += 1

print(sum(p1))

from functools import cache
@cache
def succ(n):
    return {f(n) if f(n) < 10000 else n for f in buttons}

Q = list(p2)
while Q:
    for k in succ(Q.pop()):
        if k not in p2: Q.append(k)
        p2.add(k)
print(sum(p2))
