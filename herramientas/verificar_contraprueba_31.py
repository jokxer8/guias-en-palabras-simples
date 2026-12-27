#!/usr/bin/env python3
"""Verifica modelos C/C++ completos de la contraprueba en carpetas desechables."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = re.compile(
    r"<!-- modelo-critico:([^:]+):([^>]+) -->\s*~~~(?:c|cpp)\n(.*?)\n~~~",
    re.S,
)
groups = {}
for language in ("c", "cpp"):
    source = ROOT / "programacion" / language / "practicas/evaluaciones-acumulativas-rectificacion.md"
    for group, filename, code in MODELS.findall(source.read_text(encoding="utf-8")):
        groups.setdefault(group, {})[filename] = code + "\n"

passed = []
negative = []
def check(label, condition, bad=False):
    assert condition, label
    passed.append(label)
    if bad:
        negative.append(label)
    print("OK", label)

def compile_model(directory, group, transform=None, omit=None):
    model = groups[group]
    cc = "g++" if group.startswith("cpp-") else "gcc"
    std = "c++17" if cc == "g++" else "c17"
    if not shutil.which(cc):
        raise RuntimeError(f"{cc} no disponible; ejecución pendiente")
    sources = []
    for name, code in model.items():
        if transform:
            code = transform(name, code)
        (directory / name).write_text(code, encoding="utf-8")
        if name.endswith((".c", ".cpp")) and name != omit:
            sources.append(name)
    return subprocess.run([cc, "-std=" + std, "-Wall", "-Wextra", "-Wpedantic",
                           "-Werror", *sources, "-o", "modelo"],
                          cwd=directory, capture_output=True, text=True, timeout=20)

def run(directory, *args, incoming=b""):
    return subprocess.run([str(directory / "modelo"), *args], input=incoming,
                          cwd=directory, capture_output=True, timeout=5)

def compile_ok(path, group, transform=None):
    result = compile_model(path, group, transform)
    assert result.returncode == 0, result.stderr

with tempfile.TemporaryDirectory(prefix="eps31-contraprueba-") as tmp:
    root = Path(tmp)
    def new(name):
        p = root / name
        p.mkdir()
        return p

    p = new("caja")
    compile_ok(p, "c-modulo-2")
    expected = b"2 4 0 Total: 6\n2 7 0 Total: 9\n2 4 0 Total: 6\n"
    for label, value in [("7 bytes + salto", b"ABCDEFG\n"), ("7 bytes + EOF", b"ABCDEFG"), ("1 byte", b"A\n")]:
        r = run(p, incoming=value)
        check("C 2 " + label, r.returncode == 0 and expected in r.stdout)
    for label, value in [("8 bytes", b"ABCDEFGH\n"), ("vacia", b"\n"), ("sin entrada", b"")]:
        r = run(p, incoming=value)
        check("C 2 rechaza " + label, r.returncode != 0 and b"Total:" not in r.stdout)
    p = new("caja-indice")
    compile_ok(p, "c-modulo-2", lambda n, c: c.replace("ajustar(&estantes[1], 3)", "ajustar(&estantes[0], 3)"))
    r = run(p, incoming=b"ABC\n")
    check("C 2 mutante indice", r.returncode == 0 and b"5 4 0 Total: 9" in r.stdout and expected not in r.stdout, True)
    p = new("caja-truncada")
    compile_ok(p, "c-modulo-2", lambda n, c: c.replace("siguiente != '\\n' && siguiente != EOF", "siguiente != '\\n' && siguiente != EOF && 0"))
    r = run(p, incoming=b"ABCDEFGH\n")
    check("C 2 mutante truncado", r.returncode == 0 and b"Etiqueta: ABCDEFG" in r.stdout, True)

    p = new("resumen")
    compile_ok(p, "c-modulo-3")
    r = run(p)
    check("C 3 normal/relectura", r.returncode == 0 and r.stdout == b"Total: 6\n" and (p/"resumen.txt").read_bytes() == b"Total: 6\n")
    r = run(p)
    check("C 3 segunda ejecucion no sobrescribe", r.returncode != 0 and (p/"resumen.txt").read_bytes() == b"Total: 6\n")
    p = new("resumen-preexistente")
    compile_ok(p, "c-modulo-3")
    (p/"resumen.txt").write_bytes(b"CONSERVAR")
    r = run(p)
    check("C 3 destino ocupado", r.returncode != 0 and (p/"resumen.txt").read_bytes() == b"CONSERVAR")
    p = new("resumen-directorio")
    compile_ok(p, "c-modulo-3")
    (p/"resumen.txt").mkdir()
    check("C 3 directorio rechazado", run(p).returncode != 0 and (p/"resumen.txt").is_dir())
    p = new("resumen-sin-enlace")
    r = compile_model(p, "c-modulo-3", omit="registro.c")
    check("C 3 falta implementacion", r.returncode != 0, True)
    p = new("resumen-mutante")
    compile_ok(p, "c-modulo-3", lambda n,c: c.replace('"wx"', '"w"'))
    (p/"resumen.txt").write_bytes(b"CONSERVAR")
    r = run(p)
    check("C 3 mutante w detectado", r.returncode == 0 and (p/"resumen.txt").read_bytes() != b"CONSERVAR", True)

    p = new("catalogo")
    compile_ok(p, "cpp-modulo-2")
    r = run(p)
    expected = [b"Ficha: Llave", b"Nivel: ausente", b"Original: Martillo Llave Brocha ",
                b"Orden: Brocha Llave Martillo ", b"Aceptado", b"Rechazado",
                b"Original repetido: Martillo Llave Brocha Llave ",
                b"Orden repetido: Brocha Llave Llave Martillo "]
    check("C++ 2 ficha y ausencia", r.returncode == 0 and r.stdout.splitlines()[:2] == expected[:2])
    check("C++ 2 original y orden", r.stdout.splitlines()[2:4] == expected[2:4])
    check("C++ 2 prestamo", r.stdout.splitlines()[4:6] == expected[4:6])
    check("C++ 2 duplicado conservado", r.stdout.splitlines()[6:] == expected[6:])
    p = new("catalogo-mutante-orden")
    compile_ok(p,"cpp-modulo-2",lambda n,c:c.replace("std::sort(ordenados.begin(), ordenados.end());","std::sort(titulos.begin(), titulos.end());",1))
    check("C++ 2 mutante orden original", run(p).stdout.splitlines()[2:4] != expected[2:4], True)
    p = new("catalogo-mutante-prestamo")
    compile_ok(p,"cpp-modulo-2",lambda n,c:c.replace("disponibles == 0","disponibles < 0"))
    check("C++ 2 mutante prestamo", run(p).stdout.splitlines()[4:6] != expected[4:6], True)
    p = new("catalogo-mutante-duplicado")
    compile_ok(p,"cpp-modulo-2",lambda n,c:c.replace('titulos.push_back("Llave");','/* omite repetido */'))
    check("C++ 2 mutante duplicado", run(p).stdout.splitlines()[6:] != expected[6:], True)

    p = new("lecturas")
    compile_ok(p, "cpp-modulo-3")
    (p/"lecturas.txt").write_bytes(b"Mar\n\nCosta")
    r = run(p, "lecturas.txt", "nota.txt")
    check("C++ 3 ultima linea sin salto y vacia excluida", r.returncode == 0 and r.stdout == b"Lecturas: 2\n" and (p/"nota.txt").read_bytes() == b"Lecturas: 2\n")
    r = run(p, "lecturas.txt", "nota.txt")
    check("C++ 3 no sobrescribe destino accesible", r.returncode == 4 and (p/"nota.txt").read_bytes() == b"Lecturas: 2\n")
    (p/"vacio.txt").write_bytes(b"")
    r = run(p, "vacio.txt", "nota-vacia.txt")
    check("C++ 3 vacio", r.returncode == 0 and (p/"nota-vacia.txt").read_bytes() == b"Lecturas: 0\n")
    r = run(p, "ausente.txt", "nota-ausente.txt")
    check("C++ 3 ausente", r.returncode == 1 and not (p/"nota-ausente.txt").exists())
    (p/"carpeta.txt").mkdir()
    r = run(p, "lecturas.txt", "carpeta.txt")
    check("C++ 3 destino directorio", r.returncode == 4 and (p/"carpeta.txt").is_dir())
    p = new("lecturas-sin-enlace")
    r = compile_model(p, "cpp-modulo-3", omit="lecturas.cpp")
    check("C++ 3 falta implementacion", r.returncode != 0, True)
    p = new("lecturas-mutante-vacia")
    compile_ok(p, "cpp-modulo-3", lambda n,c:c.replace("if (linea.empty()) continue;", "/* cuenta todas */"))
    (p/"lecturas.txt").write_bytes(b"Mar\n\nCosta")
    r = run(p,"lecturas.txt","nota.txt")
    check("C++ 3 mutante linea vacia", r.returncode == 0 and r.stdout != b"Lecturas: 2\n", True)
    p = new("lecturas-mutante-ausente")
    compile_ok(p,"cpp-modulo-3",lambda n,c:c.replace("if (!entrada) return 1;", "if (!entrada) return 0;"))
    r = run(p,"ausente.txt","nota.txt")
    check("C++ 3 mutante oculta ausencia", r.returncode == 0 and (p/"nota.txt").exists(), True)

print(f"Total: {len(passed)} comprobaciones, {len(negative)} controles negativos detectados.")

# Construir exactamente el conjunto de práctica de SQL 02–07 sin leer SELECT de respuesta.
import sqlite3

for number in range(2, 8):
    chapter = next((ROOT / "bases-de-datos/sql/capitulos").glob(f"{number:02d}-*.md"))
    solution = ROOT / f"bases-de-datos/sql/practicas/{number:02d}-rectifica-tu-solucion.md"
    fixture = re.search(rf"<!-- datos-contraprueba:sql-{number:02d} -->\n~~~sql\n(.*?)\n~~~",
                        chapter.read_text(encoding="utf-8"), re.S).group(1)
    full = re.search(r"<!-- prueba-modelo-31 -->\n~~~sql\n(.*?)\n~~~",
                     solution.read_text(encoding="utf-8"), re.S).group(1)
    init = "\n".join(line for line in full.splitlines() if line.startswith(("CREATE TEMP TABLE", "INSERT INTO")))
    with sqlite3.connect(":memory:") as prepared, sqlite3.connect(":memory:") as model:
        prepared.executescript(fixture)
        model.executescript(init)
        get_names = "SELECT name FROM sqlite_temp_master WHERE type='table' ORDER BY name"
        names = prepared.execute(get_names).fetchall()
        assert names == model.execute(get_names).fetchall()
        for (name,) in names:
            # Estos nombres provienen únicamente de los seis bloques ficticios publicados.
            assert re.fullmatch(r"[a-z]+",name), name
            got = prepared.execute(f'SELECT * FROM "{name}" ORDER BY rowid').fetchall()
            want = model.execute(f'SELECT * FROM "{name}" ORDER BY rowid').fetchall()
            assert got == want, (chapter,name)
        assert all(line.startswith(("CREATE","INSERT")) for line in fixture.splitlines() if line.strip())
        check(f"SQLite {number:02}: preparacion coincide con los datos del modelo", bool(names))

fixtures = ROOT / "sistemas-operativos/powershell/practicas/datos"
for folder, samples in [("01", {"vacio.txt": b"", "nota.txt": b"AB", "z.txt": b"ABC"}),
                        ("modulo-01", {"a.txt": b"", "b.txt": b"AB", "c.txt": b"ABCDEF"})]:
    for name, value in samples.items():
        check(f"Datos PowerShell {folder}/{name} (solo bytes)", (fixtures / folder / name).read_bytes() == value)
print(f"Total consolidado: {len(passed)} comprobaciones; {len(negative)} controles negativos C/C++ detectados. Los datos PowerShell no son una ejecución del cmdlet.")

# Comprueba las órdenes exactas que antes tenían una barra invertida duplicada.
shell_doc = (ROOT/"sistemas-operativos/bash/RECTIFICA-TU-SOLUCION-3.0.md").read_text()
shell_models = dict(re.findall(r"<!-- modelo-bash-critico:(\d+) -->\n~~~bash\n(.*?)\n~~~",shell_doc,re.S))
with tempfile.TemporaryDirectory(prefix="eps31-bash-") as tmp:
    work=Path(tmp)
    for key, want in [("01", b"Revisar acta\n"), ("02", b"[Aula Sur]\n[listo]\n"),
                      ("03", b"Informe mensual\nInforme mensual\n"),
                      ("07", b"Puesto A\nPuesto B\nPuesto C\nPuesto D\nTotal: 4\n")]:
        p=work/(key+".sh")
        p.write_text(shell_models[key]+"\n",encoding="utf-8")
        r=subprocess.run(["bash","--noprofile","--norc",str(p)],cwd=work,capture_output=True,timeout=5)
        check(f"Bash {key} salida exacta y saltos",r.returncode==0 and r.stdout==want and not r.stderr)
    p=work/"06.sh"
    p.write_text(shell_models["06"]+"\n",encoding="utf-8")
    for args,status,stdout,stderr in [(["Sala Norte"],0,b"Aula: Sala Norte\n",b""),
                                      ([],2,b"",b"Falta el aula.\n"),
                                      ([""],2,b"",b"Falta el aula.\n")]:
        r=subprocess.run(["bash","--noprofile","--norc",str(p),*args],cwd=work,capture_output=True,timeout=5)
        check(f"Bash 06 {args!r} salida/estado",r.returncode==status and r.stdout==stdout and r.stderr==stderr)
    p=work/"mutante.sh"
    p.write_text(shell_models["01"].replace(r"\n",r"\\n")+"\n",encoding="utf-8")
    r=subprocess.run(["bash","--noprofile","--norc",str(p)],cwd=work,capture_output=True,timeout=5)
    check("Bash duplicar barra genera texto en vez de salto",r.stdout==b"Revisar acta\\n" and r.stdout!=b"Revisar acta\n",True)

print(f"Comprobaciones agrupadas totales: {len(passed)}; {len(negative)} controles negativos detectados. Los datos PowerShell son cotejo de bytes, no ejecución de PowerShell.")
