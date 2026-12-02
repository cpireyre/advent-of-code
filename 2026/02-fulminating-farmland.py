distance = [
        [6, 1, 2, 3, 4, 5], # from red
        [5, 6, 1, 2, 3, 4], # from orange
        [4, 5, 6, 1, 2, 3], # from yellow
        [3, 4, 5, 6, 1, 2], # from green
        [2, 3, 4, 5, 6, 1], # from blue
        [1, 2, 3, 4, 5, 6] # from violet
        ]

chart = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}

def walk(p):
    position = res = 0
    for c in p:
        next = chart[c]
        res += distance[position][next]
        position = next
    return res

def rearrange(p):
    comp = {'r':6,'o':1,'y':2,'g':3,'b':4,'v':5}.get
    return "".join(sorted(p, key=comp, reverse=True))

p2 = lambda p: walk(rearrange(p))

input = open(0).read()
print(walk(input), p2(input))
