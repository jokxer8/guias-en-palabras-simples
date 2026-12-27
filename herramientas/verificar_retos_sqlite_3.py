"""Comprueba las variantes de los retos SQL 02–15 con datos explícitos del enunciado.

Ejecutar desde cualquier directorio: python3 herramientas/verificar_retos_sqlite_3.py
Solo biblioteca estándar sqlite3; cada caso abre :memory:, no toca archivos ni red.
57 comprobaciones de SQL y dos planes mostrados; las dos pruebas de claves son rechazos esperados.
No ejecuta la consola SQLite, otras bases, ni las evaluaciones acumulativas nuevas.
El enlace de ?1 usa la API de sqlite3; no comprueba permisos de archivo, rendimiento o aprendizaje.
Las consultas se reproducen a partir de datos y criterios publicados, no se extraen del Markdown:
si cambia un reto, actualiza la expectativa correspondiente al verificar.
"""
import sqlite3
n=0
def con(sql):
 c=sqlite3.connect(':memory:',isolation_level=None);c.executescript(sql);return c
def check(c,q,exp,params=()):
 global n
 got=c.execute(q,params).fetchall()
 assert got==exp,(q,got,exp)
 n+=1
c=con("CREATE TABLE inventario(codigo TEXT,revisiones INTEGER);INSERT INTO inventario VALUES ('007',0),('042',NULL),('105',2),('009',0),('011',NULL);")
check(c,"SELECT codigo FROM inventario WHERE revisiones=0 ORDER BY codigo",[('007',),('009',)])
check(c,"SELECT codigo FROM inventario WHERE revisiones IS NULL ORDER BY codigo",[('011',),('042',)])
check(c,"SELECT codigo FROM inventario WHERE revisiones IS NOT NULL ORDER BY codigo",[('007',),('009',),('105',)])
check(c,"SELECT codigo FROM inventario WHERE revisiones=NULL",[])
c=con("CREATE TABLE prestamos(id INTEGER PRIMARY KEY,tema TEXT,dias INTEGER);INSERT INTO prestamos VALUES (3,'huerto',2),(1,'cocina',2),(4,'cocina',5),(2,'historia',1),(5,'huerto',NULL),(6,'cocina',3),(7,'huerto',5);")
check(c,"SELECT id FROM prestamos WHERE tema='cocina' AND dias<=3 ORDER BY id",[(1,),(6,)])
check(c,"SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias BETWEEN 2 AND 5 ORDER BY dias,id DESC",[(3,),(1,),(6,),(7,),(4,)])
check(c,"SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias<=3 ORDER BY dias,id",[(1,),(3,),(6,)])
check(c,"SELECT id FROM prestamos WHERE dias IS NULL",[(5,)])
c=con("CREATE TABLE revisiones(sala TEXT,minutos INTEGER,estado TEXT);INSERT INTO revisiones VALUES ('Este',12,'hecha'),('Este',18,'hecha'),('Este',99,'pendiente'),('Norte',10,'hecha'),('Norte',NULL,'hecha'),('Sur',25,'hecha'),('Sur',15,'hecha'),('Sur',NULL,'hecha');")
check(c,"SELECT sala,COUNT(*) FROM revisiones WHERE estado='hecha' GROUP BY sala ORDER BY sala",[('Este',2),('Norte',2),('Sur',3)])
check(c,"SELECT sala,SUM(minutos),COUNT(minutos) FROM revisiones WHERE estado='hecha' GROUP BY sala HAVING COUNT(minutos)>=2 ORDER BY sala",[('Este',30,2),('Sur',40,2)])
check(c,"SELECT sala,COUNT(*),COUNT(minutos) FROM revisiones WHERE estado='hecha' GROUP BY sala ORDER BY sala",[('Este',2,2),('Norte',2,1),('Sur',3,2)])
c=con("CREATE TABLE manana(codigo TEXT);CREATE TABLE tarde(codigo TEXT);INSERT INTO manana VALUES('A1'),('A1'),('B2'),('C3'),('D4');INSERT INTO tarde VALUES('B2'),('D4'),('C3');")
check(c,"SELECT codigo FROM manana INTERSECT SELECT codigo FROM tarde ORDER BY codigo",[('B2',),('C3',),('D4',)])
check(c,"SELECT codigo FROM manana EXCEPT SELECT codigo FROM tarde",[('A1',)])
check(c,"SELECT codigo FROM tarde EXCEPT SELECT codigo FROM manana",[])
check(c,"SELECT codigo FROM manana UNION ALL SELECT codigo FROM tarde ORDER BY codigo",[('A1',),('A1',),('B2',),('B2',),('C3',),('C3',),('D4',),('D4',)])
schema="CREATE TABLE equipos(id INTEGER PRIMARY KEY,nombre TEXT);CREATE TABLE solicitudes(id INTEGER PRIMARY KEY,equipo_id INTEGER,estado TEXT);INSERT INTO equipos VALUES (1,'Aula'),(2,'Biblioteca'),(3,'Lab');INSERT INTO solicitudes VALUES (10,1,'abierta'),(11,1,'cerrada'),(12,2,'cerrada');"
c=con(schema+"INSERT INTO equipos VALUES (4,'Patio');INSERT INTO solicitudes VALUES (13,1,'abierta'),(14,4,'cerrada');")
check(c,"SELECT e.nombre,s.id FROM equipos e JOIN solicitudes s ON s.equipo_id=e.id ORDER BY e.id,s.id",[('Aula',10),('Aula',11),('Aula',13),('Biblioteca',12),('Patio',14)])
check(c,"SELECT e.nombre,COUNT(s.id) FROM equipos e LEFT JOIN solicitudes s ON s.equipo_id=e.id AND s.estado='abierta' GROUP BY e.id ORDER BY e.id",[('Aula',2),('Biblioteca',0),('Lab',0),('Patio',0)])
check(c,"SELECT e.nombre,COUNT(s.id),COUNT(*) FROM equipos e LEFT JOIN solicitudes s ON s.equipo_id=e.id GROUP BY e.id ORDER BY e.id",[('Aula',3,3),('Biblioteca',1,1),('Lab',0,1),('Patio',1,1)])
c=con(schema+"INSERT INTO solicitudes VALUES(13,3,'cerrada');")
check(c,"SELECT e.nombre FROM equipos e WHERE EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='cerrada') ORDER BY e.id",[('Aula',),('Biblioteca',),('Lab',)])
check(c,"SELECT e.nombre FROM equipos e WHERE NOT EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='abierta') ORDER BY e.id",[('Biblioteca',),('Lab',)])
check(c,"SELECT e.nombre FROM equipos e WHERE EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='abierta') AND EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='cerrada')",[('Aula',)])
c=con("CREATE TEMP TABLE herramientas(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL);INSERT INTO herramientas VALUES(1,'Martillo'),(2,'Llave');")
check(c,"SELECT id,nombre FROM herramientas ORDER BY id",[(1,'Martillo'),(2,'Llave')])
c.executescript("ALTER TABLE herramientas ADD COLUMN estante TEXT;INSERT INTO herramientas VALUES(3,'Lima','C');")
check(c,"SELECT id FROM herramientas WHERE estante IS NULL ORDER BY id",[(1,),(2,)])
for q in ("INSERT INTO herramientas VALUES(1,'Otra','D')","INSERT INTO herramientas VALUES(4,NULL,'D')"):
 try:c.execute(q)
 except sqlite3.IntegrityError:n+=1
 else:raise AssertionError(q)
check(c,"SELECT * FROM herramientas ORDER BY id",[(1,'Martillo',None),(2,'Llave',None),(3,'Lima','C')])
c=con("CREATE TABLE prestamos(id INTEGER PRIMARY KEY,estado TEXT NOT NULL);INSERT INTO prestamos VALUES(1,'pendiente'),(2,'devuelto');")
c.executescript("BEGIN;UPDATE prestamos SET estado='revisar' WHERE id=2;")
check(c,"SELECT * FROM prestamos ORDER BY id",[(1,'pendiente'),(2,'revisar')])
c.execute("ROLLBACK")
check(c,"SELECT * FROM prestamos ORDER BY id",[(1,'pendiente'),(2,'devuelto')])
c.executescript("BEGIN;DELETE FROM prestamos WHERE id=1;")
check(c,"SELECT * FROM prestamos",[(2,'devuelto')]);c.execute("ROLLBACK")
check(c,"SELECT * FROM prestamos ORDER BY id",[(1,'pendiente'),(2,'devuelto')])
c.execute("BEGIN")
assert c.execute("UPDATE prestamos SET estado='revisar' WHERE id=99").rowcount==0;n+=1
c.execute("UPDATE prestamos SET estado='devuelto' WHERE id=1");c.execute("ROLLBACK")
check(c,"SELECT * FROM prestamos ORDER BY id",[(1,'pendiente'),(2,'devuelto')])
c=con("CREATE TABLE envios(id INTEGER,codigo TEXT);INSERT INTO envios VALUES(1,'A'),(2,'A'),(3,'B'),(4,'B'),(5,'C'),(6,'A');")
for d,op,exp in [('DESC','=',[(4,'B'),(5,'C'),(6,'A')]),('ASC','=',[(1,'A'),(3,'B'),(5,'C')]),('DESC','>',[(1,'A'),(2,'A'),(3,'B')])]:
 check(c,f"WITH orden AS (SELECT id,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id {d}) AS n FROM envios) SELECT id,codigo FROM orden WHERE n{op}1 ORDER BY id",exp)
check(c,"SELECT COUNT(*) FROM envios",[(6,)])
c=con("CREATE TABLE talleres(id INTEGER,sala TEXT);INSERT INTO talleres VALUES(1,'Sur'),(2,'Norte'),(3,'Sur'),(4,'Este'),(5,'Sur');CREATE VIEW agenda AS SELECT id,sala FROM talleres;")
check(c,"SELECT id FROM agenda WHERE sala='Este'",[(4,)])
for t in ('agenda','talleres'):check(c,f"SELECT id FROM {t} WHERE sala='Sur' ORDER BY id",[(1,),(3,),(5,)])
print("Plan capítulo 11 antes",c.execute("EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Sur'").fetchall());c.execute("CREATE INDEX ix_sala ON talleres(sala)");print("Plan después",c.execute("EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Sur'").fetchall());check(c,"SELECT id FROM agenda WHERE sala='Sur' ORDER BY id",[(1,),(3,),(5,)])
c=con("CREATE TABLE prestamos(id INTEGER,estado TEXT);INSERT INTO prestamos VALUES(1,'abierto'),(2,'cerrado'),(3,'abierto'),(4,'pendiente'),(5,'abierto');")
for val,exp in [('pendiente',[(4,)]),('abierto',[(1,),(3,),(5,)]),('inexistente',[])]:check(c,"SELECT id FROM prestamos WHERE estado=?1 ORDER BY id",exp,(val,))
c=con("CREATE TABLE reservas(id INTEGER,estado TEXT,fecha TEXT);INSERT INTO reservas VALUES(6,'abierto','2026-12-03'),(7,'cerrado','2026-12-01'),(8,'abierto','2026-12-01'),(9,'abierto','2026-12-01');")
check(c,"SELECT id FROM reservas WHERE estado='abierto' ORDER BY fecha,id",[(8,),(9,),(6,)])
check(c,"SELECT estado,COUNT(*) FROM reservas GROUP BY estado ORDER BY estado",[('abierto',3),('cerrado',1)])
check(c,"SELECT COUNT(*) FROM reservas",[(4,)])
check(c,"SELECT id FROM reservas WHERE estado='cerrado' ORDER BY fecha,id",[(7,)])
c=con("CREATE TABLE lectores(id INTEGER PRIMARY KEY,nombre TEXT);CREATE TABLE prestamos(id INTEGER PRIMARY KEY,lector_id INTEGER,estado TEXT);INSERT INTO lectores VALUES(1,'Ana'),(2,'Luis'),(3,'Eva'),(4,'Noa');INSERT INTO prestamos VALUES(11,1,'abierto'),(12,1,'cerrado'),(13,2,'abierto'),(14,4,'abierto'),(15,2,'cerrado');")
for val,exp in [('cerrado',[('Ana',1),('Luis',1),('Eva',0),('Noa',0)]),('abierto',[('Ana',1),('Luis',1),('Eva',0),('Noa',1)])]:check(c,"SELECT l.nombre,COUNT(p.id) FROM lectores l LEFT JOIN prestamos p ON l.id=p.lector_id AND p.estado=? GROUP BY l.id ORDER BY l.id",exp,(val,))
check(c,"SELECT l.nombre FROM lectores l JOIN prestamos p ON l.id=p.lector_id GROUP BY l.id HAVING COUNT(p.id)>=2 ORDER BY l.id",[('Ana',),('Luis',)])
check(c,"SELECT COUNT(*) FROM prestamos WHERE estado='abierto'",[(3,)])
c=con("CREATE TABLE lectores(id INTEGER PRIMARY KEY,nombre TEXT);CREATE TABLE eventos(fila INTEGER PRIMARY KEY,codigo INTEGER,lector_id INTEGER,estado TEXT);INSERT INTO lectores VALUES(1,'Ana'),(2,'Luis');INSERT INTO eventos VALUES(1,100,1,'abierto'),(2,100,1,'abierto'),(3,101,9,'abierto'),(4,102,2,'cerrado'),(5,102,2,'abierto'),(6,103,8,'cerrado');")
check(c,"SELECT codigo,COUNT(*) FROM eventos GROUP BY codigo HAVING COUNT(*)>1 ORDER BY codigo",[(100,2),(102,2)])
check(c,"SELECT fila FROM eventos e WHERE NOT EXISTS(SELECT 1 FROM lectores l WHERE l.id=e.lector_id) ORDER BY fila",[(3,),(6,)])
check(c,"SELECT estado,COUNT(*) FROM eventos GROUP BY estado ORDER BY estado",[('abierto',4),('cerrado',2)])
c.executescript("BEGIN;UPDATE eventos SET lector_id=1 WHERE fila=6;");check(c,"SELECT lector_id FROM eventos WHERE fila=6",[(1,)]); c.execute("ROLLBACK"); check(c,"SELECT lector_id FROM eventos WHERE fila=6",[(8,)])
check(c,"SELECT codigo,COUNT(*) FROM eventos GROUP BY codigo HAVING COUNT(*)>1 ORDER BY codigo",[(100,2),(102,2)])
print("SQL",sqlite3.sqlite_version,n,"comprobaciones correctas")
