"""Modelo de diseño (Python), no ejecución de Excel VBA."""
def check(a,b):assert a==b,(a,b)
def summarize(rows):
    out={}
    for name,n in rows:out[name]=out.get(name,0)+n
    return out
check(summarize([('Norte',3),('Sur',0),('Norte',3),('Sur',8)]),{'Norte':6,'Sur':8})
check(summarize([('A',4),('B',0),('A',9),('B',2)]),{'A':13,'B':2})
rows=[('Este',5),('Oeste',1),('Este',5),('Oeste',0)]
check(summarize(rows),{'Este':10,'Oeste':1})
check(summarize(rows+[('Este',7)]),{'Este':17,'Oeste':1})
rows=[('Caja',0),('Papel',4),('Caja',7),('Papel',4),('Caja',2)]
check(summarize(rows),{'Caja':9,'Papel':8})
check(summarize(rows+[('Caja',3)]),{'Caja':12,'Papel':8})
check(summarize(list(set(rows))),{'Caja':9,'Papel':4})
rows=[('Norte',2),('Sur',7),('Norte',2),('Sur',0),('Norte',6)]
check(summarize(rows),{'Norte':10,'Sur':7})
check(summarize(rows+[('Sur',5)]),{'Norte':10,'Sur':12})
check(sum(n for _,n in rows+[('Sur',5)]),22)
print('10 contrastes de diseño: OK (no ejecución Excel VBA)')
