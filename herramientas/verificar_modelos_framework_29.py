import sqlite3
# Contrastes de diseño, no lenguaje C# ni motor EF.
tests = 0
def check(x):
 global tests
 assert x
 tests+=1
def total(p,q): return p*q
def cajas(q):
 if not 1<=q<=8: return None
 return (q+3)//4
for p,q,expected in [(4,3,12),(7,3,21),(2,5,10),(9,5,45),(0,4,0),(6,4,24),(3,1,3),(3,4,12),(5,1,5),(5,4,20),(2,3,6),(8,3,24)]:
 check(total(p,q)==expected)
check(total(2,3)!=total(8,3)); check(total(8,3)!=2*3)
for q,expected in [(1,1),(4,1),(5,2),(8,2),(0,None),(9,None),(2,1),(10,None),(6,2),(7,2),(3,1)]:
 check(cajas(q)==expected)
check(cajas(8)!=None); check(cajas(6)!=6//4); check(cajas(4)==4//4)
c=sqlite3.connect(':memory:')
c.execute('create table Material (Nombre text,Cantidad int)')
c.executemany('insert into Material values (?,?)',[('Papel',1),('Cinta',3),('Tinta',5)])
for lim,out in [(3,[('Cinta',3),('Tinta',5)]),(5,[('Tinta',5)]),(6,[]),(1,[('Cinta',3),('Papel',1),('Tinta',5)]),(4,[('Tinta',5)])]:
 check(c.execute('select Nombre,Cantidad from Material where Cantidad >= ? order by Nombre',(lim,)).fetchall()==out)
check(c.execute('select Nombre,Cantidad from Material where Cantidad > ? order by Nombre',(3,)).fetchall()!=[('Cinta',3),('Tinta',5)])
print('Framework: ',tests,'contrastes de diseño Python/SQLite')
tests=0
rows=[(11,'Norte',0),(12,'Norte',3),(13,'Sur',0)]
check(len({r[0] for r in rows})==3)
check(len({r[1] for r in rows})==2)
check([r[0] for r in rows if r[2]==0]==[11,13])
rows.append((14,'Sur',0));check(len({r[0] for r in rows})==4);check([r[0] for r in rows if r[2]==0]==[11,13,14])
def classify(family,dest,read,migrate,need_migrate):
 return family=='EF6' and dest=='4.8' and read and (migrate or not need_migrate)
check(not classify('ADO.NET','4.8',True,False,False))
check(not classify('EF Core','8',True,True,False))
check(classify('EF6','4.8',True,False,False))
check(not classify('EF6','4.8',True,False,True))
check(classify('EF6','4.8',True,True,True))
check(set([9,10])-set([9])=={10})
check(set([2,3])-set([2,4])=={3})
check(set([2,4])-set([2,3])=={4})
print('EF6: ',tests,'contrastes de diseño Python')
