"""SQLite-only checks: extract the exact SQL blocks published in the rectification.
Does not validate shell, performance, other engines or a student's competence.
Run from any directory with Python 3 and sqlite3: python3 verificar_modelos_31.py
"""
from pathlib import Path
import re
import sqlite3
import sys

ROOT = Path(__file__).resolve().parent
checks = 0

def assert_equal(got, expected, desc):
    global checks
    assert got == expected, f"{desc}: got {got!r}, expected {expected!r}"
    checks += 1

def extract(path, marker):
    match = re.search(r"<!-- "+re.escape(marker)+r" -->\n~~~sql\n(.*?)\n~~~", path.read_text(), re.S)
    assert match, f"Missing published code {path.name} {marker}"
    return match.group(1)

def run(sql, params=()):
    db = sqlite3.connect(":memory:", isolation_level=None)
    result = []
    for part in sql.split(";"):
        part = part.strip()
        if not part:
            continue
        if "?1" in part:
            for p in params:
                result.append(db.execute(part, (p,)).fetchall())
        else:
            cur = db.execute(part)
            if cur.description:
                rows = cur.fetchall()
                # Preserve plan evidence, not exact plan shape for all SQLite versions.
                result.append(rows if not part.startswith("EXPLAIN QUERY PLAN") else [("plan", len(rows) > 0)])
    return db, result

def rows(*v):
    return [(x,) for x in v]

expect = {
    2:[rows("007","009"),rows("011","042"),rows("007","009","105"),[],rows(2),rows(3)],
    3:[rows(1,6),rows(3,1,6,7,4),rows(1,3,6),rows(5)],
    4:[[("Este",2),("Norte",2),("Sur",3)],[("Este",30,2),("Sur",40,2)],[("Este",2,2),("Norte",2,1),("Sur",3,2)]],
    5:[rows("B2","C3","D4"),rows("A1"),rows("A1","A1","B2","B2","C3","C3","D4","D4"),[],rows("B2","C3","D4")],
    6:[[("Aula",10),("Aula",11),("Aula",13),("Biblioteca",12),("Patio",14)],[("Aula",2),("Biblioteca",0),("Lab",0),("Patio",0)],[("Aula",3,3),("Biblioteca",1,1),("Lab",1,0),("Patio",1,1)]],
    7:[rows("Aula","Biblioteca","Lab"),rows("Biblioteca","Lab"),rows("Aula")],
    8:[[(1,"Martillo"),(2,"Llave")],rows(1,2),[(1,"Martillo",None),(2,"Llave",None),(3,"Lima","C")]],
    9:[[(1,"pendiente"),(2,"revisar")],[(1,"pendiente"),(2,"devuelto")],[(2,"devuelto")],[(1,"pendiente"),(2,"devuelto")],[],[(1,"pendiente"),(2,"devuelto")],[(1,"revisar"),(2,"devuelto")],[(1,"pendiente"),(2,"devuelto")]],
    10:[[(4,"B"),(5,"C"),(6,"A")],[(1,"A"),(3,"B"),(5,"C")],[(6,"A",1),(2,"A",2),(1,"A",3),(4,"B",1),(3,"B",2),(5,"C",1)],rows(6)],
    11:[rows(4),rows(1,3,5),rows(1,3,5),[("plan",True)],[("plan",True)],rows(1,3,5)],
    12:[rows(4),rows(1,3,5),[]],
    13:[rows(8,9,6),[("abierto",3),("cerrado",1)],rows(4),rows(7)],
    14:[[("Ana",1),("Luis",1),("Eva",0),("Noa",0)],[("Ana",2),("Luis",2)],[("Ana",1),("Luis",1),("Eva",0),("Noa",1)],rows(3)],
    15:[[(100,2),(102,2)],rows(3,6),[("abierto",4),("cerrado",2)],rows(6),rows(3),rows(3,6),rows(6)],
}
for n, expected in expect.items():
    sql=extract(ROOT/f"{n:02d}-rectifica-tu-solucion.md","prueba-modelo-31")
    db, actual=run(sql,("pendiente","abierto","inexistente") if n==12 else ())
    assert_equal(len(actual),len(expected),f"chapter {n} query count")
    for i,(got,want) in enumerate(zip(actual,expected),1):
        assert_equal(got,want,f"chapter {n} result {i}")
    if n==8:
        for bad in ("INSERT INTO herramientas VALUES(1,'Duplicado','A')","INSERT INTO herramientas VALUES(4,NULL,'A')"):
            try:
                db.execute(bad)
            except sqlite3.IntegrityError:
                assert_equal(True,True,"constraint rejected")
            else:
                raise AssertionError("Invalid row accepted")
        assert_equal(db.execute("SELECT id FROM herramientas ORDER BY id").fetchall(),rows(1,2,3),"valid data unchanged")
    db.close()

mods = {
1:[[(3,"arte",None),(13,"música",None),(1,"arte",0),(12,"música",1),(5,"arte",2),(2,"música",3),(4,"música",3),(6,"música",4)],rows(2,4,12),[("arte",3,2,2),("música",5,4,11)]],
2:[rows("B2"),rows("A1"),rows("C3"),rows("A1","B2","C3"),rows("A1","A1","B2","B2","C3"),[(1,1),(2,0),(3,0),(4,1)],rows(3),[(1,"confirmado"),(2,"pendiente"),(3,"pendiente"),(4,"confirmado")],[(1,1),(2,1),(3,0),(4,1)],[(1,"confirmado"),(2,"pendiente"),(3,"pendiente"),(4,"confirmado")]],
3:[[(2,"X",1),(1,"X",2),(5,"Y",1),(3,"Y",2),(7,"Z",1),(6,"Z",2),(4,"Z",3)],[(2,"X"),(5,"Y"),(7,"Z")],[(1,"abierto"),(3,"abierto"),(5,"abierto"),(6,"abierto")],[(2,"cerrado"),(4,"cerrado"),(7,"cerrado")],[("plan",True)],[("plan",True)],rows(7)],
}
mutations = 0
for n, expected in mods.items():
    sql=extract(ROOT/"rectifica-evaluaciones-modulos.md",f"prueba-modulo-31-{n}")
    db, actual=run(sql,("abierto","cerrado") if n==3 else ())
    assert_equal(len(actual),len(expected),f"module {n} query count")
    for i,(got,want) in enumerate(zip(actual,expected),1): assert_equal(got,want,f"module {n} result {i}")
    # Deliberately incomplete SQL; these must fail the same exact assertion.
    variants={
        1:[("SELECT id,area,horas FROM becas ORDER BY horas",mods[1][0]),("SELECT id FROM becas WHERE area='música' AND horas=3 ORDER BY id",mods[1][1]),("SELECT id FROM becas WHERE area='música' AND horas<3 ORDER BY id",mods[1][1]),("SELECT id FROM becas WHERE area='música' AND COALESCE(horas,0)<=3 ORDER BY id",mods[1][1]),("SELECT id FROM becas WHERE area='música' ORDER BY id",mods[1][1]),("SELECT area,COUNT(*),COUNT(*),SUM(horas) FROM becas GROUP BY area ORDER BY area",mods[1][2])],
        2:[("SELECT s.id,COUNT(*) FROM socios s LEFT JOIN pagos p ON p.socio_id=s.id AND p.estado='confirmado' GROUP BY s.id ORDER BY s.id",mods[2][5]),("SELECT s.id,COUNT(p.id) FROM socios s LEFT JOIN pagos p ON p.socio_id=s.id WHERE p.estado='confirmado' GROUP BY s.id ORDER BY s.id",mods[2][5]),("SELECT s.id FROM socios s WHERE NOT EXISTS(SELECT 1 FROM pagos p WHERE p.socio_id=s.id AND p.estado='confirmado') ORDER BY s.id",mods[2][6]),("SELECT codigo FROM manana UNION SELECT codigo FROM tarde ORDER BY codigo",mods[2][4])],
        3:[("SELECT MIN(fila),codigo FROM donaciones GROUP BY codigo ORDER BY codigo",mods[3][1]),("WITH orden AS(SELECT fila,codigo,ROW_NUMBER() OVER(ORDER BY fila DESC) AS n FROM donaciones) SELECT fila,codigo FROM orden WHERE n=1 ORDER BY codigo",mods[3][1]),("SELECT fila,estado FROM informe WHERE estado='cerrado' ORDER BY fila",mods[3][2]),("SELECT fila,codigo,estado FROM donaciones WHERE estado='abierto' ORDER BY fila",mods[3][2])],
    }[n]
    for query, correct in variants:
        assert_equal(db.execute(query).fetchall()!=correct,True,"deliberately incomplete SQL detected")
        mutations += 1
    db.close()

# Both literal student fixtures must exactly match the model's initialization.
enunciado = ROOT.parent / "EVALUACIONES-POR-MODULOS.md"
rectificacion = ROOT / "rectifica-evaluaciones-modulos.md"
for datos_marca, modelo_marca in [
    ("datos-modulo-1-original", "prueba-modulo-31-1"),
    ("datos-modulo-1-segundo-intento", "prueba-modulo-31-1-repeticion"),
]:
    datos = extract(enunciado, datos_marca)
    modelo = extract(rectificacion, modelo_marca)
    inicializacion = modelo.split("SELECT id,area,horas")[0].strip()
    assert_equal(datos.strip(), inicializacion, f"{datos_marca} exact initialization")

# Test each sign/filter decision on both original and recovery case.
repeticion = extract(rectificacion, "prueba-modulo-31-1-repeticion")
esperado = [
    [(8,"arte",None),(15,"música",None),(7,"arte",0),(14,"música",1),
     (9,"música",2),(10,"música",2),(11,"música",3)],
    rows(9,10,14),
    [("arte",2,1,0),("música",5,4,8)],
]
db, actual = run(repeticion)
assert_equal(actual, esperado, "module 1 second attempt published block")
db.close()

# Run the whole original/restored code on fresh in-memory DBs; mutate only one
# filter rule, summary expression or order. Compare the exact published result.
for etiqueta, codigo, limite, esperado in [
    ("original", extract(rectificacion, "prueba-modulo-31-1"), 3, mods[1]),
    ("second attempt", repeticion, 2, esperado),
]:
    filtro = f"horas<={limite}"
    for nombre, original, defecto in [
        ("equality only", filtro, f"horas={limite}"),
        ("strict inequality", filtro, f"horas<{limite}"),
        ("missing limit", f" AND {filtro}", ""),
        ("NULL treated as zero", filtro, f"COALESCE(horas,0)<={limite}"),
        ("wrong count of measurements", "COUNT(horas)", "COUNT(*)"),
        ("missing tie-break", "ORDER BY horas,id", "ORDER BY horas"),
    ]:
        assert codigo.count(original) == 1, (etiqueta, nombre)
        db, actual = run(codigo.replace(original, defecto, 1))
        assert_equal(actual != esperado, True, f"{etiqueta}: {nombre} detected")
        mutations += 1
        db.close()
        db, restaurado = run(codigo)
        assert_equal(restaurado, esperado, f"{etiqueta}: restored after {nombre}")
        db.close()

# Independent recovery must detect the same equality bug on a context
# that Astra did not name explicitly (chapter 03).
repaso = extract(ROOT / "03-rectifica-tu-solucion.md", "prueba-repaso-32")
datos = extract(ROOT.parent / "capitulos/03-ordena-y-filtra-resultados.md",
                "datos-contraprueba:repaso-sql-03")
assert_equal(datos.strip(), repaso.split("SELECT id FROM prestamos", 1)[0].strip(),
             "chapter 03 recovery fixture identical")
esperado = [rows(9,12), rows(9,8,10), rows(8,9,12), rows(11)]
db, actual = run(repaso)
assert_equal(actual, esperado, "chapter 03 recovery literal results")
for nombre, alternativa, indice in [
    ("equality", "WHERE tema='cocina' AND dias=3", 0),
    ("strict interval", "WHERE tema IN ('cocina','huerto') AND dias>3 AND dias<4", 1),
    ("NULL as zero", "WHERE tema IN ('cocina','huerto') AND COALESCE(dias,0)<=3", 2),
]:
    orden = "ORDER BY dias ASC,id DESC" if indice == 1 else "ORDER BY id"
    mutada = db.execute(f"SELECT id FROM prestamos {alternativa} {orden}").fetchall()
    assert_equal(mutada != esperado[indice], True, f"chapter 03 {nombre} detected")
    mutations += 1
    db2, restored = run(repaso)
    assert_equal(restored, esperado, f"chapter 03 restored after {nombre}")
    db2.close()
db.close()

print(f"SQLite {sqlite3.sqlite_version}; Python {sys.version.split()[0]}; {checks} checks, including {mutations} deliberately incorrect variants detected.")
