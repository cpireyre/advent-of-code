p1 = p2 = 0
for L in open(0).read().split():
    a,b,c,d = eval(L.replace('-',','))
    p1 += (a-c)*(b-d) <= 0
    p2 += a <= d and c <= b
print(p1,p2)
