"""Modelo de árbol, regla de fila y rangos: NO Oracle Database ni PL/SQL."""
def niveles(filas):
    r={}
    def visitar(padre,n):
        for id_,p in filas:
            if p==padre:
                r[id_]=n
                visitar(id_,n+1)
    visitar(None,1)
    return r
assert niveles([(1,None),(2,1),(3,2),(4,1)]) == {1:1,2:2,3:3,4:2}
assert niveles([(10,None),(11,10),(12,10),(13,11)]) == {10:1,11:2,12:2,13:3}
assert niveles([(3,None),(4,3),(5,4)])=={3:1,4:2,5:3}
assert len(set([(1,2),(2,1),(1,2)]))==2
assert len(set([(1,2),(1,3),(1,2)]))==2
def admite(v): return v>=0
for v,esperado in [(-2,False),(0,True),(8,True),(-1,False),(1,True)]: assert admite(v)==esperado
def rango(v,limite): return 'A' if v<limite else ('B' if v<limite*2 else 'fuera')
for v,expected in [(0,'A'),(49,'A'),(50,'B'),(99,'B'),(100,'fuera')]: assert rango(v,50)==expected
assert {21,22}!={21,23}
assert {21,22}=={22,21}
# Mutación y restauración del límite.
assert (lambda v:v>0)(0)!=admite(0)
assert (lambda v:'A' if v<=50 else 'B')(50)!=rango(50,50)
assert admite(0)
assert rango(50,50)=='B'
print('21 contrastes de diseño; sin ejecución de Oracle Database')
