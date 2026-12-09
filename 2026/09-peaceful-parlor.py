from itertools import product

G = open(0).read().split()
R,C = len(G),len(G[0])

get       = lambda r,c: G[r][c] if 0<=r<R and 0<=c<C else '#'
get_      = lambda u:   get(*u)
neighbors = lambda r,c: [(r-1,c),(r,c+1),(r+1,c),(r,c-1)]

def connect(u):
    n,e,s,w = list(map(get_, neighbors(*u)))

    # at least two obstacles
    match [n,e,s,w]:
        case ['#',_,'#',_]: return '-'
        case ['#','#',_,_]: return '7'
        case ['#',_,_,'#']: return 'F'
        case [_,'#','#',_]: return 'J'
        case [_,_,'#','#']: return 'L'
        case [_,'#',_,'#']: return '|'

    # must connect to neighbors
    if e in "J7-" and w in "-LF": return '-'
    if w in "LF-" and s in "|LJ": return '7'
    if s in "JL|" and e in "7-J": return 'F'
    if n in "F7|" and w in "LF-": return 'J'
    if n in "F7|" and e in "-J7": return 'L'
    if n in "F7|" and s in "LJ|": return '|'

    # must not connect to neighbors
    if n in "-JL#" and s in "-7F#": return '-'
    if n in "JL-#" and e in "|LF#": return '7'
    if w in "|J7#" and n in "-LJ#": return 'F'
    if s in "-7F#" and e in "|LF#": return 'J'
    if s in "-7F#" and w in "|J7#": return 'L'
    if e in "|LF#" and w in "|J7#": return '|'

    return '.'

while True:
    print()
    connected = 0
    for r in range(R):
        for c in range(C):
            if G[r][c] == '#': print('#',end='')
            elif get(r,c) != '.': print(get(r,c),end='')
            else:
                print(connect((r,c)),end='')
                xs = list(G[r])
                xs[c] = connect((r,c))
                connected += xs[c] != '.'
                G[r] = ''.join(xs)
        print('\n',end='')
    if connected == 0: break

cost = {'#':0,'.':0,'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
factor = lambda r,c: 1 + r + 1000*c
p1 = sum(cost[get(*u)]*factor(*u) for u in product(range(R),range(C)))
print(p1)
