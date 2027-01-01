"""SQLite/Python contrastan datos y decisiones, no SQL Oracle ni PL/SQL."""
import sqlite3
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE fichas(id INTEGER,cantidad INTEGER); CREATE TABLE zonas(zona TEXT,cantidad INTEGER); CREATE TABLE catalogo(id INTEGER); CREATE TABLE pedidos(producto INTEGER,cantidad INTEGER);')
def query(sql): return con.execute(sql).fetchall()
con.executemany('INSERT INTO fichas VALUES(?,?)',[(9,4),(5,5),(3,5),(8,7),(2,None),(6,0)])
assert query('SELECT id FROM fichas WHERE cantidad>=5 ORDER BY cantidad DESC,id ASC')==[(8,),(3,),(5,)]
assert query('SELECT id FROM fichas WHERE cantidad>5 ORDER BY cantidad DESC,id ASC')==[(8,)]
assert query('SELECT id FROM fichas WHERE cantidad>=5 ORDER BY cantidad DESC,id DESC')==[(8,),(5,),(3,)]
assert query('SELECT id FROM fichas WHERE cantidad>=5 ORDER BY cantidad DESC,id ASC')==[(8,),(3,),(5,)]
con.execute('UPDATE fichas SET cantidad=6 WHERE id=9')
assert query('SELECT id FROM fichas WHERE cantidad>=5 ORDER BY cantidad DESC,id ASC')==[(8,),(9,),(3,),(5,)]
con.executemany('INSERT INTO zonas VALUES(?,?)',[('Este',0),('Este',None),('Este',8),('Oeste',4),('Oeste',4)])
assert query('SELECT zona,count(*),count(cantidad),sum(cantidad) FROM zonas GROUP BY zona ORDER BY zona')==[('Este',3,2,8),('Oeste',2,2,8)]
assert query('SELECT zona,count(*),count(distinct cantidad),sum(distinct cantidad) FROM zonas GROUP BY zona ORDER BY zona')==[('Este',3,2,8),('Oeste',2,1,4)]
con.execute('INSERT INTO zonas VALUES(?,?)',('Oeste',None))
assert query('SELECT zona,count(*),count(cantidad),sum(cantidad) FROM zonas GROUP BY zona ORDER BY zona')==[('Este',3,2,8),('Oeste',3,2,8)]
con.executemany('INSERT INTO catalogo VALUES(?)',[(1,),(2,),(3,)])
con.executemany('INSERT INTO pedidos VALUES(?,?)',[(1,2),(1,3),(2,0)])
q='SELECT c.id,count(p.producto),sum(p.cantidad) FROM catalogo c LEFT JOIN pedidos p ON c.id=p.producto GROUP BY c.id ORDER BY c.id'
assert query(q)==[(1,2,5),(2,1,0),(3,0,None)]
assert query(q.replace('LEFT JOIN','JOIN'))==[(1,2,5),(2,1,0)]
assert query(q.replace('count(p.producto)','count(*)'))==[(1,2,5),(2,1,0),(3,1,None)]
assert query(q)==[(1,2,5),(2,1,0),(3,0,None)]
con.execute('INSERT INTO pedidos VALUES(3,2)')
assert query(q)==[(1,2,5),(2,1,0),(3,1,2)]
def quota(n,price,fixed,threshold,inclusive=False):
    if n is None or n<0:return -1
    return n*price+(fixed if (n<=threshold if inclusive else n<threshold) else 0)
assert [quota(n,10,6,3) for n in [0,2,3,4,-1,None]]==[6,26,30,40,-1,-1]
assert quota(3,10,6,3,True)==36
assert quota(3,10,6,3)==30
assert [quota(n,12,8,4) for n in [-2,0,3,4,5,None]]==[-1,8,44,48,60,-1]
assert quota(4,12,8,4,True)==56
assert quota(4,12,8,4)==48
assert quota(1,12,8,4)==20
def lookup(rows,id):
    vals=[v for i,v in rows if i==id]
    return 'Sin coincidencia' if not vals else 'Ambiguo' if len(vals)>1 else vals[0]
rows=[(1,0),(2,12),(2,13)]
assert lookup(rows,1)==0
assert lookup(rows,3)=='Sin coincidencia'
assert lookup(rows,2)=='Ambiguo'
assert max(v for i,v in rows if i==2)==13
assert lookup(rows+[(3,7)],3)==7
def batch(current,rows):
    tentative=current.copy()
    errors=[]
    for i,v in rows:
        if i in tentative:errors.append((i,'duplicado'))
        if v<0:errors.append((i,'negativo'))
        tentative[i]=v
    return (current.copy() if errors else tentative),errors
start={11:2}
assert batch(start,[(10,5),(11,0),(12,-3),(13,7)])==(start,[(11,'duplicado'),(12,'negativo')])
assert batch(start,[(10,5),(14,0),(12,3),(13,7)])==({11:2,10:5,14:0,12:3,13:7},[])
assert batch({8:2},[(9,0),(8,1)])==({8:2},[(8,'duplicado')])
print('28 aserciones de diseño SQLite/Python; motor Oracle y PL/SQL pendientes')
