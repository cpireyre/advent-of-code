from itertools import product
from collections import deque
from time import sleep

G = open(0).read().split()
R,C = len(G),len(G[0])

get       = lambda r,c: G[r][c] if 0<=r<R and 0<=c<C else '#'
get_      = lambda u:   get(*u)
neighbors = lambda r,c: [(r-1,c),(r,c+1),(r+1,c),(r,c-1)]

def show(G):
    box = {
    '#': '#', '.': '.',
    '|': '│',
    '-': '─',
    'F': '┌',
    '7': '┐',
    'L': '└',
    'J': '┘'
}
    R,C = len(G),len(G[0])
    for r in range(R):
        for c in range(C):
            print(box[G[r][c]], end='')
        print()
    print()
    sleep(0.001)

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
    connected = 0
    for r in range(R):
        for c in range(C):
            if G[r][c] == '#':
                pass
                # print('#',end='')
            elif get(r,c) != '.':
                pass
                # print(get(r,c),end='')
            else:
                # print(connect((r,c)),end='')
                xs = list(G[r])
                xs[c] = connect((r,c))
                connected += xs[c] != '.'
                G[r] = ''.join(xs)
        # print('\n',end='')
    if connected == 0: break

cost = {'#':0,'.':0,'|': 2,'-': 3,'F':5,'7':7,'L':11,'J':13}
factor    = lambda r,c: 1 + r + 1000*c
traceCost = lambda u  : cost[get(*u)] * factor(*u)
p1 = sum(map(traceCost, product(range(R),range(C))))

def connect_maybe(u):
    res = {*"|-F7LJ"}
    n,e,s,w = list(map(get_, neighbors(*u)))

    # breaks direct connections
    if n in "#-LJ" or s in "#-F7": res -= {'|'}
    if e in "#|FL" or w in "#|J7": res -= {'-'}
    if e in "#|FL" or s in "#-F7": res -= {'F'}
    if s in "#-7F" or w in "#|7J": res -= {'7'}
    if n in "#-LJ" or e in "#|LF": res -= {'L'}
    if n in "#-LJ" or w in "#|7J": res -= {'J'}

    # neighbor can't connect
    if w in "-FL" or e in "J-7": res -= {'|'}
    if n in "|F7" or s in "|JL": res -= {'-'}
    if w in "-LF" or n in "|F7": res -= {'F'}
    if n in "|F7" or e in "-7J": res -= {'7'}
    if w in "-FL" or s in "|LJ": res -= {'L'}
    if e in "-7J" or s in "|LJ": res -= {'J'}

    return res

out = lambda r,c: not (0<=r<R and 0<=c<C)

def backtrack(u,remaining,seen):
    show(G)
    # possibly look for cycles at each step
    # if found cycle of degree < R*C, abort
    # make a neighbors() fn that takes the
    # pipe shape as input
    if u in seen: return False
    if not remaining: return True
    if out(*u) or get_(u) != '.': return False
    if any(0 < cycle(v) < R*C for v in product(range(R),range(C))):
        return False
    for t in connect_maybe(u):
        r,c = u
        orig = G[r][c]
        # can't really afford this probably
        xs = list(G[r]); xs[c] = t; G[r] = ''.join(xs)
        if any(backtrack(n,remaining-1,seen|{u}) for n in neighbors(*u)):
           return True
        xs = list(G[r]); xs[c] = orig; G[r] = ''.join(xs)
    return False

remaining_ = sum(get_(u) == '.' for u in product(range(R),range(C)))
for u in product(range(R),range(C)):
    if backtrack(u,remaining_,set()) == True:
        show(G)
        break
