"""Contrastes aritméticos independientes, NO ejecución de MATLAB ni cronometraje."""
def tasa(n,m=8,t=10): return t if n>=m else 0
assert [tasa(n) for n in (7,8,9)]==[0,10,10]
assert [10 if n>8 else 0 for n in (7,8,9)]==[0,0,10]
assert [tasa(n) for n in (7,8,9)]==[0,10,10]
assert [tasa(n,12,5) for n in (11,12,13)]==[0,5,5]
assert [5 if n>12 else 0 for n in (11,12,13)]==[0,0,5]
for v,esperado in [([2,0,5],[6,0,15]),([1,4,0],[3,12,0]),([0,3,1],[0,9,3])]:
    ciclo=[]
    for n in v:ciclo.append(n*3)
    assert ciclo==esperado
    assert list(map(lambda n:n*3,v))==esperado
assert [n<=6 for n in (-1,0,4,6,7)]==[True,True,True,True,False]
assert [0<=n<=6 for n in (-1,0,4,6,7)]==[False,True,True,True,False]
def prod(q,p): return [[a*b for a,b in zip(x,y)] for x,y in zip(q,p)]
assert prod([[1,0],[2,3]],[[4,7],[3,2]])==[[4,0],[6,6]]
assert prod([[1,0],[0,3]],[[4,7],[3,2]])==[[4,0],[0,6]]
assert prod([[3,2],[0,5]],[[2,7],[4,3]])==[[6,14],[0,15]]
assert prod([[3,2],[4,5]],[[2,7],[4,3]])==[[6,14],[16,15]]
assert prod([[3,2],[1,5]],[[2,7],[4,3]])==[[6,14],[4,15]]
v=[3,0,4,2]; assert sum(n<3 for n in v)==2
v[1]=3; assert sum(n<3 for n in v)==1
assert sum(n<=3 for n in v)==3
assert 3*8+0*5==24
assert 3*8+4*5==44
filas=[('K',4),('L',3),('K',0),('K',8)]
assert [(sum(v for k,v in filas if k==g),sum(k==g for k,v in filas)) for g in ['K','L']]==[(12,3),(3,1)]
assert (2+12,9+3)==(14,12)
assert [n>=14 for n in (13,14,15)]==[False,True,True]
assert [n>14 for n in (13,14,15)]==[False,False,True]
print('27 aserciones de modelo aritmético; no MATLAB.')
