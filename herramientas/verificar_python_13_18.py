"""Pruebas reproducibles de soluciones y variantes 13–18; solo carpetas temporales."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRACTICES = ROOT / "programacion/python/practicas"
CHAPTERS = ROOT / "programacion/python/capitulos"
COUNTS = {}

def code(path):
    return re.findall(r"~~~python\n(.*?)\n~~~", path.read_text(encoding="utf-8"), re.S)

def solutions(n):
    return code(PRACTICES / f"{n:02d}-rectifica-tu-solucion.md")

def run(folder, args, *, inp="", status=0, out=None, stderr_part=None):
    p = subprocess.run([str(a) for a in args], cwd=folder, input=inp,
                       text=True, capture_output=True, timeout=30)
    assert p.returncode == status, (args, p)
    if out is not None:
        assert p.stdout == out, (args, p.stdout, out)
    if stderr_part is not None:
        assert stderr_part in p.stderr, p.stderr
    return p

def count(n, v=1):
    COUNTS[n] = COUNTS.get(n, 0) + v

def venv_cases():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        for project in ("biblioteca", "conversion", "diagnostico"):
            q = p / project
            q.mkdir()
            run(q, [sys.executable, "-m", "venv", "--without-pip", ".venv"])
            assert (q / ".venv/pyvenv.cfg").is_file()
            count(13)
            if project != "biblioteca":
                (q / "minutos.py").write_text(solutions(13)[0], encoding="utf-8")
                interp = q / (".venv/Scripts/python.exe" if sys.platform == "win32" else ".venv/bin/python")
                run(q, [sys.executable, "-B", "minutos.py"], out="Entorno aislado: False\nMinutos: 120\n")
                run(q, [interp, "-B", "minutos.py"], out="Entorno aislado: True\nMinutos: 120\n")
                count(13, 2)

def rule_tests():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        src, test = solutions(14)
        def setup(factor, data, expected_factor=None):
            (p / "cajas.py").write_text(src.replace("* 6", f"* {factor}"), encoding="utf-8")
            methods = ""
            for i, (v, expected) in enumerate(data):
                methods += f"    def test_{i}(self):\n        self.assertEqual(cajas.botellas({v}), {expected})\n\n"
            (p / "prueba_cajas.py").write_text("import unittest\nimport cajas\nclass PruebasCajas(unittest.TestCase):\n"+methods, encoding="utf-8")
        for factor, table, failures in [
            (8, [(0, 0), (3, 24)], 0),
            (6, [(2, 12), (4, 24), (0, 0)], 0),
            (5, [(2, 12), (4, 24), (0, 0)], 2),
            (6, [(2, 12), (4, 24), (0, 0)], 0),
            (7, [(0, 0), (3, 21), (5, 35)], 0),
            (6, [(0, 0), (3, 21), (5, 35)], 2),
            (7, [(0, 0), (3, 20), (5, 35)], 1),
            (7, [(0, 0), (3, 21), (5, 35)], 0),
        ]:
            setup(factor, table)
            r = run(p, [sys.executable, "-B", "-m", "unittest", "-v", "prueba_cajas"],
                    status=1 if failures else 0)
            assert f"Ran {len(table)} tests" in r.stderr
            assert (f"failures={failures}" in r.stderr) if failures else ("OK" in r.stderr)
            count(14)

def physical(n, source, filename, cases):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p/"verificador.py").write_text(source, encoding="utf-8")
        data = p / filename
        for value, status, out in cases:
            if data.exists(): data.unlink()
            if value is not None: data.write_bytes(value)
            run(p, [sys.executable, "-B", "verificador.py"], status=status, out=out)
            assert (data.read_bytes() if data.exists() else None) == value
            count(n)

def text_cases():
    source = code(next(CHAPTERS.glob("15-*.md")))[0]
    physical(15, source, "asistentes.txt", [
        (b"Ana\nLuis\nSol\n",0,"Válidas: 3\nInválidas: 0\n"),
        (b"  \n",1,"Válidas: 0\nInválidas: 1\n")])
    physical(15, solutions(15)[0], "etiquetas.txt", [
        (b"AB12\nZZ99\n",0,"Válidas: 2\nInválidas: 0\n"),
        (b"Q1\n",1,"Válidas: 0\nInválidas: 1\n"),
        (b"  \nABCDE\n",1,"Válidas: 0\nInválidas: 2\n"),
        (b"",1,"Válidas: 0\nInválidas: 0\n"),
        (None,2,"No pude leer la lista de etiquetas.\n"),
        (b"\xff",2,"No pude leer la lista de etiquetas.\n")])

def easy_cases():
    cases = [
        [("Ana\n","Nombre: Hola, Ana\n"),("  Luis\n","Nombre: Hola, Luis\n"),("   \n","Nombre: Falta el nombre\n")],
        [("2\n3\n","Meriendas: Bebidas: Total: 115\n"),("0\n0\n","Meriendas: Bebidas: Total: 0\n"),("-1\n2\n","Meriendas: Bebidas: Cantidad inválida\n"),("dos\n1\n","Meriendas: Escribe números enteros\n")],
        [(str(a)+"\n","Turnos solicitados: "+b+"\n") for a,b in [(3,"Restan: 9"),(12,"Restan: 0"),(13,"No hay suficientes turnos"),(0,"Cantidad inválida"),(-2,"Cantidad inválida"),("tres","Escribe un número entero")]]
    ]
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        for i, group in enumerate(cases):
            (p/"reto.py").write_text(solutions(16)[i], encoding="utf-8")
            for inp, exp in group:
                run(p,[sys.executable,"-B","reto.py"],inp=inp,out=exp)
                count(16)

def intermediate_cases():
    source = solutions(17)
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        cases = [
            ('["20", "15", "tres", "-5", "0"]',[('["20", "15", "tres", "-5", "0"]',"Total: 35\nInválidos: 3\n"),('["10", "5"]',"Total: 15\nInválidos: 0\n"),('[]',"Total: 0\nInválidos: 0\n"),('["mal", "7"]',"Total: 7\nInválidos: 1\n")]),
            ('[" Papel ", "tinta", "papel", "", "TINTA"]',[('[" Papel ", "tinta", "papel", "", "TINTA"]',"papel 2\ntinta 2\nVacíos: 1\n"),('["grapas", "GRAPAS"]',"grapas 2\nVacíos: 0\n"),('[" ", ""]',"Vacíos: 2\n"),('[]',"Vacíos: 0\n")])]
        for i,(old, variants) in enumerate(cases):
            assert old in source[i]
            for new,exp in variants:
                (p/"reto.py").write_text(source[i].replace(old,new), encoding="utf-8")
                run(p,[sys.executable,"-B","reto.py"],out=exp)
                count(17)
        (p/"reto.py").write_text(source[2], encoding="utf-8")
        for data,exp in [(b"2\nmal\n3\n0\n","Pedidos: 2\nTotal: 5\nInválidos: 2\n"),(b"1\n4\n","Pedidos: 2\nTotal: 5\nInválidos: 0\n"),(b"","Pedidos: 0\nTotal: 0\nInválidos: 0\n"),(None,"No pude leer pedidos.txt\n"),(b"2\n\xff","No pude leer pedidos.txt\n")]:
            f = p/"pedidos.txt"
            if f.exists(): f.unlink()
            if data is not None: f.write_bytes(data)
            run(p,[sys.executable,"-B","reto.py"],out=exp)
            assert (f.read_bytes() if f.exists() else None)==data
            count(17)

def advanced_cases():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        src, tests = solutions(18)
        (p/"verificador.py").write_text(src,encoding="utf-8")
        (p/"test_verificador.py").write_text(tests,encoding="utf-8")
        r = run(p,[sys.executable,"-B","-m","unittest","-v"])
        assert "Ran 5 tests" in r.stderr and "OK" in r.stderr
        count(18,5)
        mixed=b"codigo,cantidad\nA01,3\nB02,5\nA01,8\nC03,cero\n,2\nD04,0\nE05\n"
        cases=[(mixed,1,(2,5,8)),(b"codigo,cantidad\nA01,3\nB02,5\n",0,(2,0,8)),(b"codigo,cantidad\n",1,(0,0,0)),(b"",2,None),(b"id,cantidad\n",2,None),(None,2,None),(b'codigo,cantidad\n"A01,3\n',2,None),(mixed,1,(2,5,8)),(b"codigo,cantidad\nA01,mal\nA01,3\n",1,(1,1,3)),(b"codigo,cantidad\nA01,3\n\xff",2,None)]
        previous = None
        for data,status,expected in cases:
            f=p/"inventario.csv"
            if f.exists(): f.unlink()
            if data is not None: f.write_bytes(data)
            r=run(p,[sys.executable,"-B","verificador.py"],status=status)
            report=json.loads(r.stdout)
            if expected is None:
                assert report=={"error":"No pude verificar el CSV"}
            else:
                assert tuple(report[k] for k in ("validas","invalidas","total"))==expected
            if data==mixed:
                assert report["errores"] == [{"registro":4,"motivo":"duplicado"},{"registro":5,"motivo":"cantidad"},{"registro":6,"motivo":"codigo"},{"registro":7,"motivo":"cantidad"},{"registro":8,"motivo":"estructura"}]
                if previous is not None: assert r.stdout==previous
                previous=r.stdout
            assert (f.read_bytes() if f.exists() else None)==data
            count(18)

def main():
    venv_cases(); rule_tests(); text_cases(); easy_cases(); intermediate_cases(); advanced_cases()
    print("Comprobaciones por capítulo (incluye procesos, archivos y 5 pruebas unitarias):", COUNTS)
    print(f"Total {sum(COUNTS.values())}; Python {sys.version.split()[0]}. No certifica aprendizaje.")

if __name__ == "__main__":
    main()
