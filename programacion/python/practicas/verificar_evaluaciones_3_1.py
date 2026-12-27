"""Comprobaciones de EPS 3.1. Ejecuta directamente los bloques Python publicados.

Python 3.12+, biblioteca estándar y carpetas temporales. No usa datos reales.
Las mutaciones se aplican solo al texto copiado en memoria, nunca a Markdown.
"""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
EVAL = HERE / "EVALUACIONES-RECTIFICACION.md"
CAP = HERE.parent / "capitulos"
CASOS = []


def bloques(texto):
    return re.findall(r"~~~python\n(.*?)\n~~~", texto, re.S)


def run(code, args=(), inputs="", files=None):
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        for name, data in (files or {}).items():
            p = base / name
            if isinstance(data, bytes):
                p.write_bytes(data)
            else:
                p.write_text(data, encoding="utf-8")
        (base / "programa.py").write_text(code, encoding="utf-8")
        proc = subprocess.run([sys.executable, "programa.py", *args],
                              cwd=base, input=inputs, text=True,
                              capture_output=True, timeout=10)
        after = {p.name: p.read_bytes() for p in base.glob("*") if p.is_file()}
        return proc.returncode, proc.stdout, proc.stderr, after


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError((label, actual, expected))
    CASOS.append(label)


def capbloque(n, marker):
    texto = next(CAP.glob(f"{n:02d}-*.md")).read_text()
    return next(b for b in bloques(texto) if marker in b)


def main():
    # New guided bridges, actual Markdown source.
    code = capbloque(4, 'input("Visitantes: ")')
    for n, expected in [(1, "Falta alguien"), (2, "Entrada permitida"),
                        (8, "Entrada permitida"), (9, "Sin espacio")]:
        ret, stdout, _, _ = run(code, inputs=str(n) + "\n")
        check(f"04 puente {n}", (ret, stdout.split("Visitantes: ")[1].strip()), (0, expected))
    code = capbloque(6, "def costo(cantidad, precio):")
    check("06 dos parámetros", run(code)[:2], (0, "21\n"))
    check("06 variante cero", run(code.replace("costo(3, 7)", "costo(0, 7)"))[:2], (0, "0\n"))
    code = capbloque(7, "def contar(paquetes):")
    check("07 desempaquetado", run(code)[:2], (0, "3 6\n"))
    check("07 vacío", run(code.replace("contar([4, 0, 2])", "contar([])"))[:2], (0, "0 0\n"))
    code = capbloque(8, 'open("informe-prueba.txt"')
    check("08 dos líneas", run(code)[3]["informe-prueba.txt"], b"Grupos: 3\nTotal: 12")
    check("08 variante cero", run(code.replace("grupos = 3", "grupos = 0"))[3]["informe-prueba.txt"], b"Grupos: 0\nTotal: 0")
    code = capbloque(9, 'open("aviso.txt"')
    check("09 ausencia", run(code)[:2], (0, "No pude leer el archivo\n"))
    check("09 presente", run(code, files={"aviso.txt": "Listo"})[:2], (0, "Listo\n"))
    check("09 codificación", run(code, files={"aviso.txt": b"\xff"})[:2], (0, "No pude leer el archivo\n"))
    code = capbloque(10, 'for fila in [["R1"]')
    check("10 orden validación", run(code)[:2], (0, "Revisar\nRevisar\nForma válida\n"))
    code = capbloque(12, 'from calculos import etiquetas')
    modulo = capbloque(12, 'def etiquetas(cajas):')
    check("12 importación sin efecto", run(code, files={"calculos.py": modulo})[:2], (0, "6\n"))
    # Evaluations: extract exact Markdown solutions instead of maintaining separate implementation.
    code_a, segunda_a, code_b, reglas, lector, verificador, unitarias = bloques(EVAL.read_text())
    for n, expect in [(-1, "Cantidad insuficiente"), (0, "Cantidad insuficiente"),
                      (1, "Total: 7"), (6, "Total: 42"), (7, "Cantidad excedida")]:
        ret, out, _, _ = run(code_a, inputs=f"{n}\n")
        check(f"A {n}", (ret, out.split("Fichas: ")[1].strip()), (0, expect))
    # Deliberate mutation is expected to give a WRONG answer; the criterion detects it.
    ret, out, _, _ = run(code_a.replace("cantidad > 6", "cantidad >= 6"), inputs="6\n")
    check("A mutación frontera detectada", (ret, out.split("Fichas: ")[1].strip()), (0, "Cantidad excedida"))
    for datos, expect in [([3, 0, 5, 2], (3, 10)), ([], (0, 0)),
                          ([0, 0], (0, 0)), ([3, 0, 7, 2], (3, 12)), ([0, 2, 0, 2], (2, 4))]:
        variant = code_b.replace("revisar([3, 0, 5, 2])", f"revisar({datos!r})")
        ret, out, _, files = run(variant)
        report = f"Activos: {expect[0]}\nTotal: {expect[1]}"
        check(f"B {datos}", (ret, out, files["informe.txt"].decode()), (0, report + "\n", report))
    mut = code_b.replace("if cantidad > 0:", "if cantidad >= 0:").replace("revisar([3, 0, 5, 2])", "revisar([0, 2, 0, 2])")
    check("B mutación contar cero", run(mut)[1], "Activos: 4\nTotal: 4\n")
    for label, raw, expect in [
        ("mixto", "R1,4\nR2,mal\nR3,-1\nR4,2\nR5\n", {"aceptados":2,"rechazados":3,"total":6}),
        ("vacío", "", {"aceptados":0,"rechazados":0,"total":0}),
        ("coma y blanco", '"R, especial",3\n   ,2\n', {"aceptados":1,"rechazados":1,"total":3}),
        ("ausente", None, None), ("ilegible", b"R1,4\n\xff", None)
    ]:
        inputs = {"reglas.py": reglas}
        if raw is not None:
            inputs["taller.csv"] = raw
        ret, out, _, after = run(lector, files=inputs)
        actual = json.loads(after["informe.json"]) if "informe.json" in after else None
        check(f"C {label}", (ret, actual), (0, expect))
        if raw is not None:
            original = raw.encode() if isinstance(raw, str) else raw
            check(f"C {label} fuente intacta", after["taller.csv"], original)
        if expect is None:
            check(f"C {label} aviso", out, "No pude revisar el origen\n")
    ret, out, _, after = run(lector, files={"reglas.py": reglas,"taller.csv":"R1,4\n","informe.json":"conservar"})
    check("C no sobrescribe", (ret,out,after["informe.json"]), (0,"No se pudo crear el informe\n",b"conservar"))
    ret,out,_,after = run("import reglas", files={"reglas.py":reglas})
    check("C import sin informe", (ret,out,"informe.json" in after),(0,"",False))
    # Introduce an intentionally incomplete validator and make sure the case distinguishes it.
    regla_mut = reglas.replace(' or not fila[0].strip()', '')
    ret, out, _, after = run(lector, files={"reglas.py":regla_mut,"taller.csv":'"R, especial",3\n   ,2\n'})
    check("C mutación nombre blanco detectada", json.loads(after["informe.json"]),{"aceptados":2,"rechazados":0,"total":5})
    # D: same implementation exact, JSON output and state checked.
    for label, raw, status, expected in [
        ("encabezado solo","codigo,cantidad\n",1,{"validas":0,"invalidas":0,"total":0,"errores":[]}),
        ("duplicados válidos","codigo,cantidad\nA01,2\nA01,3\n",0,{"validas":2,"invalidas":0,"total":5,"errores":[]}),
        ("valor/forma","codigo,cantidad\nB02,0\nC03\n",1,{"validas":0,"invalidas":2,"total":0,"errores":[{"registro":2,"motivo":"cantidad"},{"registro":3,"motivo":"estructura"}]}),
        ("ausente",None,2,{"error":"No pude verificar el CSV"}),
        ("UTF8 inválido",b"codigo,cantidad\nA,2\n\xff",2,{"error":"No pude verificar el CSV"}),
        ("encabezado erróneo","id,cantidad\nA,2\n",2,{"error":"No pude verificar el CSV"}),
        ("comilla incompleta",'codigo,cantidad\nA,2\n"B,3\n',2,{"error":"No pude verificar el CSV"}),
    ]:
        input_files={} if raw is None else {"inventario.csv":raw}
        ret,out,_,after=run(verificador,files=input_files)
        check(f"D {label}",(ret,json.loads(out)),(status,expected))
        if raw is not None:
            check(f"D {label} sin cambios",after["inventario.csv"],raw.encode() if isinstance(raw,str) else raw)
    # Actual unit tests extracted from the evaluation.
    ret,out,err,_=run("import unittest\nif __name__ == '__main__': unittest.main(module='test_verificador')\n",
                      files={"test_verificador.py":unitarias,"verificador.py":verificador})
    check("D grupo de pruebas exactas", ret, 0)
    if "Ran 24 tests" not in err:
        raise AssertionError(err)
    # Deliberate old-style duplicate rejection (mutation) must fail exact published unit test.
    mutant=verificador.replace("    validas = 0","    codigos = []\n    validas = 0",1).replace(
        "        validas += 1","        if codigo in codigos:\n            errores.append({'registro':numero,'motivo':'duplicado'})\n            continue\n        codigos.append(codigo)\n        validas += 1",1)
    ret,out,err,_=run("import unittest\nif __name__ == '__main__': unittest.main(module='test_verificador')\n",
                     files={"test_verificador.py":unitarias,"verificador.py":mutant})
    check("D mutación duplicado detectada", ret, 1)
    if "test_repetidos_validos" not in err or "FAILED" not in err:
        raise AssertionError(err)
    for name in CASOS:
        print("OK", name)
    print(f"{len(CASOS)} comprobaciones, incluidas detecciones de cuatro reglas deliberadamente defectuosas y un grupo de 11 unitarias y 13 pruebas de integración. {sys.version.split()[0]}.")


if __name__ == "__main__":
    main()
