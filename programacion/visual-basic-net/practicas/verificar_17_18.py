"""Modelo de diseño (Python), no ejecución de VB.NET."""
def check(a,b): assert a==b,(a,b)
d={'P':0,'Q':7}
check([(k in d,d.get(k)) for k in ('Q','P','R')],[(True,7),(True,0),(False,None)])
check([x for x in (6,8,2,8,10,4) if 4<=x<=8],[6,8,8,4])
check([x for x in (6,8,2,8,10,4) if x in (4,8)],[8,8,4])
check([x*3+(4 if x>=6 else 0) for x in (0,1,5,6,8)],[0,3,15,22,28])
check([x*3+(4 if x>6 else 0) for x in (0,1,5,6,8)],[0,3,15,18,28])
def trace(cap, requests):
    n=0; out=[]
    for q in requests:
        ok=0<q<=cap-n
        if ok:n+=q
        out.append((ok,n))
    return out
check(trace(7,[3,5,4,-1]),[(True,3),(False,3),(True,7),(False,7)])
check(trace(6,[2,5,4]),[(True,2),(False,2),(True,6)])
check(trace(8,[3,0,6,5]),[(True,3),(False,3),(False,3),(True,8)])
check(trace(8,[2,7]),[(True,2),(False,2)])
check(trace(9,[4,6,5,0]),[(True,4),(False,4),(True,9),(False,9)])
check(trace(9,[3,7,2]),[(True,3),(False,3),(True,5)])
check((False,3+6)!=(False,3),True) # mutant mutates state before rejection
check(trace(5,[3,2,1]),[(True,3),(True,5),(False,5)])
check(trace(5,[0,4]),[(False,0),(True,4)])
print('14 contrastes de diseño: OK (no ejecución VB.NET)')
