"""Contrastes de diseño de recursos y SQL literal en SQLite; no ejecuta VBA, Word ni ACE."""
from pathlib import Path
import re
import sqlite3
checks=0
def check(a,b):
 global checks
 assert a==b,(a,b)
 checks+=1
def ownership(app,doc):return (['doc.Close'] if doc else [])+(['app.Quit'] if app else [])
check(ownership(True,True),['doc.Close','app.Quit'])
check(ownership(True,False),['app.Quit'])
check(ownership(False,False),[])
check('Word ajeno' not in ownership(True,False),True)
leccion=Path(__file__).resolve().parents[1]/"capitulos/14-sql-local-depuracion-y-seguridad.md"
sql=re.search(r'cmd.CommandText = "([^"]+)"',leccion.read_text()).group(1)
for data, cases in [
 ([('Caja',0),('Caja',4),('Taza',2)], [('Caja',[0,4]),('Taza',[2]),('Nada',[]),("A'B",[])]),
 ([('Lapiz',0),('Lapiz',6),('Regla',1)], [('Lapiz',[0,6]),('Regla',[1]),('Goma',[])]),
 ([('Pan',0),('Pan',3),('Sal',1)], [('Pan',[0,3]),('Sal',[1]),("D'Ana",[])]),
 ([("D'Ana",0),("D'Ana",5),('Sol',2)], [("D'Ana",[0,5]),('Sol',[2]),('Ausente',[])])
]:
 with sqlite3.connect(':memory:') as c:
  c.execute('CREATE TABLE Inventario (Nombre TEXT, Stock INTEGER)')
  c.executemany('INSERT INTO Inventario VALUES (?,?)',data)
  for name,expected in cases:
   check([row[1] for row in c.execute(sql,(name,))],expected)
  check(c.execute('SELECT Nombre, Stock FROM Inventario').fetchall(),data)
print(checks,'contrapruebas de diseño (Python; SQLite',sqlite3.sqlite_version,')')
