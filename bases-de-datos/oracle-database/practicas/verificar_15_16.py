"""Contrapruebas documentales: no ejecutan Oracle, PL/SQL, ni Data Pump."""
checks=0
def check(cond):
    global checks
    assert cond
    checks+=1
# modelo aritmético de los binds, no parser SQL
for a,b,want in [(3,8,24),(0,8,0),(2,12,24),(3,7,21),(4,9,36),(4,0,0),(5,7,35),(3,12,36)]:
    check(a*b==want)
check(3+8!=24)
check(3*8==24)
# esquema/resolución e identidad independientes
for user,schema,dest,allowed in [('LECTOR','CATALOGO','LOCAL',True),('AUTOR','CATALOGO','REMOTO',False),('OPERADOR','CATALOGO','REMOTO',False),('LECTOR','PRUEBA','DESCONOCIDO',False)]:
    check((dest=='LOCAL')==allowed)
    check(user!=schema)
# aceptación de restauración: identidades, valores y PK
def ok(src,dst,pk):
    return dict(src)==dict(dst) and pk
for src,dst,pk,expect in [
([(1,0),(2,5)],[(1,0)],True,False),
([(10,4),(11,0)],[(10,4),(12,0)],False,False),
([(10,4),(11,0)],[(10,4),(11,0)],True,True),
([(10,4),(11,0)],[(10,4),(11,0)],False,False),
([(1,0),(2,5)],[(1,1),(2,5)],True,False),
([(50,0),(51,8)],[(50,0),(52,8)],False,False),
([(7,0),(8,3)],[(7,0),(9,3)],False,False)]:
    check(ok(src,dst,pk)==expect)
check(len([(50,0),(51,8)])==len([(50,0),(52,8)]))
check(not ok([(50,0),(51,8)],[(50,0),(52,8)],True))
check(ok([(50,0),(51,8)],[(50,0),(51,8)],True))
for value,expect in [(-1,False),(0,True),(8,True),(-3,False),(4,True)]:
    check((value>=0)==expect)
for x,e in [(59,'A'),(60,'B'),(78,'B'),(119,'B')]:check(('A' if x<60 else 'B')==e)
print(f'{checks} contrastes de diseño Oracle; motor NO ejecutado')
