from z3 import *
L = open(0).read().splitlines()
S = Solver()

for l in L:
    loc,_,*xs = l.split(' ')
    if xs[0] == 'at':
        A = eval(xs[1])
        S.add(Real(loc + "_x") == A[0])
        S.add(Real(loc + "_y") == A[1])
    if xs[0] == 'between':
        A,B = xs[1],xs[3]
        S.add(2 * Real(loc + "_x") == Real(A + "_x") + Real(B + "_x"))
        S.add(2 * Real(loc + "_y") == Real(A + "_y") + Real(B + "_y"))
    if xs[1] == 'from':
        x,y = eval(xs[0])
        Ax,Ay = Real(xs[2] + "_x"),Real(xs[2] + "_y")
        S.add(Real(loc + "_x") == x + Ax)
        S.add(Real(loc + "_y") == y + Ay)

if S.check() == sat:
    m = S.model()
    shovel_x = m.evaluate(Real("SHOVEL_x"))
    shovel_y = m.evaluate(Real("SHOVEL_y"))
    print((shovel_x,shovel_y))
    x_x = m.evaluate(Real("X_x"))
    x_y = m.evaluate(Real("X_y"))
    print((x_x,x_y))
else:
    print(S)
