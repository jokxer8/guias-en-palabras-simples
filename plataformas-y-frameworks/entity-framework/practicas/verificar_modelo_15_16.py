"""Modelo de datos sintéticos Python; no runtime EF6 ni motor SQL."""
def counts(padres,hijos): return [(x,sum(y==x for y in hijos)) for x in padres]
assert counts([8,9,10],[8,10,8])==[(8,2),(9,0),(10,1)]
assert counts([8,9,10],[8,10,8,9])==[(8,2),(9,1),(10,1)]
assert 99 not in [8,9,10]
assert [x for x in counts([8,9,10],[8,10,8]) if x[1]]!=counts([8,9,10],[8,10,8])
def movimiento(a,b,t,confirmar):
    intermedio=(a-t,b)
    return intermedio, (a-t,b+t) if confirmar else (a,b)
assert movimiento(8,3,5,False)==((3,3),(8,3))
assert movimiento(8,3,5,True)==((3,3),(3,8))
assert movimiento(8,3,2,False)[1]==(8,3)
assert movimiento(8,3,2,True)[1]==(6,5)
assert sum((3,3))!=sum((8,3))
assert counts([1,2,3],[2,2])==[(1,0),(2,2),(3,0)]
assert counts([1,2,3],[2,2,3])==[(1,0),(2,2),(3,1)]
assert counts([7,8,9],[7,9])==[(7,1),(8,0),(9,1)]
assert counts([7,8,9],[7,9,8])==[(7,1),(8,1),(9,1)]
assert len({('Norte',0),('Norte',0),('Sur',2)})!=3
def consulta(datos,minimo):return [x for x in datos if x[1]>=minimo]
art=[(4,0),(5,2),(6,2)]
assert consulta(art,2)==[(5,2),(6,2)]
assert consulta(art,3)==[]
assert consulta(art,0)==art
assert [x for x in art if x[1]>2]!=consulta(art,2)
orden=[(70,0),(71,4),(72,5),(73,4)]
assert consulta(orden,4)==[(71,4),(72,5),(73,4)]
assert consulta(orden,5)==[(72,5)]
assert consulta(orden,6)==[]
assert consulta(orden,0)==orden
assert consulta(orden,3)==consulta(orden,4)
assert [x for x in orden if x[1]>4]!=consulta(orden,4)
assert consulta([(1,0),(2,3),(3,3)],3)==[(2,3),(3,3)]
print('25 grupos de aserciones Python: relaciones, transacción modelada, filtros y variantes; sin EF6 ni SQL.')
