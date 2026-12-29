"""Contrastes de diseño; SQL literal en SQLite, no ejecuta VB.NET."""
from pathlib import Path
import re, sqlite3
p=Path(__file__).resolve().parents[1]
texto=(p/"capitulos/12-acceso-seguro-a-datos.md").read_text()
prep=re.search(r'preparar.CommandText = "([^"]+)"',texto).group(1)
sql=re.search(r'consulta.CommandText = "([^"]+)"',texto).group(1)
count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
with sqlite3.connect(":memory:") as db:
    db.executescript(prep)
    for nombre,esperado in [("Lápiz",[("Lápiz",2),("Lápiz",4)]),("Goma",[("Goma",0)]),("Ausente",[]),("A'B",[])]:
        check(db.execute(sql,{"nombre":nombre}).fetchall(),esperado)
    mutante=sql.replace("ORDER BY","AND stock > 0 ORDER BY")
    check(db.execute(mutante,{"nombre":"Goma"}).fetchall(),[])
    check(db.execute(sql,{"nombre":"Goma"}).fetchall(),[("Goma",0)])
    check(db.execute("SELECT count(*) FROM inventario").fetchone()[0],3)
def model(s):
    try: n=int(s)
    except ValueError: return "formato"
    if not -(2**31)<=n<2**31:return "rango"
    if not 1<=n<=5:return "rechazo"
    return n*7
for s,expected in [("nada","formato"),("0","rechazo"),("1",7),("3",21),("5",35),("6","rechazo"),("2147483648","rango")]:
    check(model(s),expected)
check(model("0")!="formato",True)
print(count,"contrastes de diseño; SQLite",sqlite3.sqlite_version,"; no VB.NET")
