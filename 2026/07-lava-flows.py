from z3 import *

# eval() plus z3
# Importantly, make sure to
# Real() instead of Int()

S = Solver()
for l in open(0).read().splitlines():
    loc,_,*xs = l.split(' ')
    if xs[0] == 'at':
        x,y = eval(xs[1])
        S.add(Real(loc+"x") == x)
        S.add(Real(loc+"y") == y)
    if xs[0] == 'between':
        A,B = xs[1],xs[3]
        S.add(2*Real(loc+"x") == Real(A+"x")+Real(B+"x"))
        S.add(2*Real(loc+"y") == Real(A+"y")+Real(B+"y"))
    if xs[1] == 'from':
        x,y   = eval(xs[0])
        Ax,Ay = Real(xs[2]+"x"),Real(xs[2]+"y")
        S.add(Real(loc+"x") == x+Ax)
        S.add(Real(loc+"y") == y+Ay)

assert(S.check() == sat); m = S.model()
p1 = m.evaluate(Real("SHOVELx")),m.evaluate(Real("SHOVELy"))
p2 = m.evaluate(Real("Xx")),     m.evaluate(Real("Xy"))
print(p1,p2)
