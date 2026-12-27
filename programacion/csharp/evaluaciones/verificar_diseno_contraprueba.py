"""Comprueba el diseño discriminante con los datos de Markdown; NO ejecuta .NET.

Se reproducen únicamente reglas matemáticas, identidad y orden con Python.
No valida sintaxis C#, APIs .NET, archivos producidos ni resultados de un alumno.
"""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ENCARGO = (HERE / "EVALUACIONES.md").read_text(encoding="utf-8")
MODELO = (HERE / "RECTIFICA-EVALUACIONES.md").read_text(encoding="utf-8")
CAP8 = (HERE.parent / "capitulos/08-filtra-y-ordena-datos-con-linq.md").read_text(encoding="utf-8")
CONTRASTES = []


def comprobar(nombre, obtenido, esperado):
    assert obtenido == esperado, (nombre, obtenido, esperado)
    CONTRASTES.append(nombre)
    print("OK", nombre, obtenido)


def ids(registros, omite_titulo=False, agrega_id=False):
    pendientes = [r for r in registros if not r[3]]
    if omite_titulo:
        return [r[0] for r in sorted(pendientes, key=lambda r: r[2])]
    if agrega_id:
        return [r[0] for r in sorted(pendientes, key=lambda r: (r[2], r[1], r[0]))]
    # Python sorted es estable. Para estos títulos BMP, el criterio de código
    # coincide con el orden ordinal de estas cadenas concretas; no prueba .NET.
    return [r[0] for r in sorted(pendientes, key=lambda r: (r[2], r[1]))]


def main():
    # Módulo 1: valores interiores dan una condición necesaria, no una nota.
    for meta, entradas, interior, faltan in [
        (12, [0, 5, 12, 13, -1], 5, 7),
        (9, [0, 4, 9, 10, -1], 4, 5),
    ]:
        correcto = {n: meta - n if 0 <= n <= meta else None for n in entradas}
        extremos = {n: meta - n if n in (0, meta) else None for n in entradas}
        superior_exclusivo = {n: meta - n if 0 <= n < meta else None for n in entradas}
        comprobar(f"M1 meta {meta} valor interior", correcto[interior], faltan)
        comprobar(f"M1 meta {meta} mutación solo extremos", [n for n in entradas if correcto[n] != extremos[n]], [interior])
        comprobar(f"M1 meta {meta} mutación límite exclusivo", [n for n in entradas if correcto[n] != superior_exclusivo[n]], [meta])
    comprobar("M1 recuento de true", sum([True, False, True, False]), 2)
    comprobar("M1 contar todo detectado con solo false", len([False]) != sum([False]), True)

    # Extraer tabla original del módulo 2 y constructores literales del modelo.
    tabla = re.findall(r"^\| (X\d+) \| ([^|]+?) \| (\d+) \| (true|false) \| ([^|]+?) \|$", ENCARGO, re.M)
    registros = [(i, t, int(p), e == "true") for i, t, p, e, _ in tabla]
    duraciones = {i: int(d) for i, _, _, _, d in tabla if d.strip().isdigit()}
    constructores = re.findall(r'new\("(X\d+)","([^"]+)",(\d+),(true|false)\)', MODELO)
    fuente_modelo = [(i, t, int(p), e == "true") for i, t, p, e in constructores]
    comprobar("M2 datos del enunciado y del modelo coinciden", fuente_modelo, registros)
    comprobar("M2 cinco IDs distintos", len({r[0] for r in registros}), 5)
    comprobar("M2 normal vista correcta", ids(registros), ["X4", "X3", "X1", "X5"])
    comprobar("M2 sin título falla", ids(registros, omite_titulo=True), ["X3", "X4", "X1", "X5"])
    comprobar("M2 criterio ID oculta defecto en normal", ids(registros, agrega_id=True), ids(registros))
    orden_variante = re.search(r"Segundo conjunto obligatorio: \*\*([^*]+)\*\*", ENCARGO).group(1).split(", ")
    variante = [next(r for r in registros if r[0] == i) for i in orden_variante]
    comprobar("M2 segundo conjunto", orden_variante, ["X5", "X2", "X3", "X4", "X1"])
    comprobar("M2 empate exacto llegada invertida", ids(variante), ["X4", "X3", "X5", "X1"])
    comprobar("M2 criterio ID detectado por variante", ids(variante, agrega_id=True), ["X4", "X3", "X1", "X5"])
    comprobar("M2 todos entregados vista vacía", ids([(i, t, p, True) for i, t, p, e in variante]), [])
    comprobar("M2 fuente original conservada en traza", [r[0] for r in registros], ["X1", "X2", "X3", "X4", "X5"])
    comprobar("M2 duraciones cero/ausencia", (duraciones.get("X1"), "X4" in duraciones), (0, False))
    comprobar("M2 clave por título pierde identidad", len({r[1] for r in registros}) < len(registros), True)
    oportunidad = [("P2","Z",1,False), ("P3","A",1,False), ("P1","Z",1,False), ("P4","A",0,True)]
    comprobar("M2 segunda oportunidad", ids(oportunidad), ["P3","P2","P1"])
    comprobar("M2 segunda oportunidad criterio ID falla", ids(oportunidad, agrega_id=True), ["P3","P1","P2"])

    # Módulo 3: toma el JSON literal del encargo y comprueba la regla, no archivos.
    raw = re.search(r"Prepara fuente\.json con (\[.*?\])\.", ENCARGO).group(1)
    fuente = json.loads(raw)
    copia = [dict(r) for r in fuente]
    for r in copia:
        if r["Id"] == 22:
            r["Lista"] = True
    esperado = [(21,"Solicitud",False),(22,"Solicitud",True),(23,"Entrega",True)]
    comprobar("M3 cambio limitado", [(r["Id"],r["Titulo"],r["Lista"]) for r in copia], esperado)
    comprobar("M3 ID 99 ausente", any(r["Id"] == 99 for r in fuente), False)
    mutante = [dict(r) for r in fuente]
    next(r for r in mutante if r["Titulo"] == "Solicitud")["Lista"] = True
    comprobar("M3 primera coincidencia por título falla", [r["Lista"] for r in mutante], [True,False,True])
    mutante_todas = [dict(r) for r in fuente]
    for r in mutante_todas:
        if r["Titulo"] == "Solicitud":
            r["Lista"] = True
    comprobar("M3 todas las coincidencias por título fallan", [r["Lista"] for r in mutante_todas], [True,True,True])
    comprobar("M3 traza fuente sin cambio", [r["Lista"] for r in fuente], [False,False,True])

    # Capítulo 07: cambiar ambas A ocultaba selección por título.
    anticipado = [True,True,False]
    por_titulo = [t in ("A","B") for t in ("A","B","A")]
    comprobar("07 seleccionar por título no cumple", por_titulo != anticipado, True)
    # Capítulo 08: extracto de las tres tarjetas publicado.
    tarjetas = [(i,t,int(p),False) for i,t,p in re.findall(r'new\("([ZA]\d+)","([^"]+)",(\d+)\)', CAP8.replace('", "', '","').replace('", ', '",'))]
    comprobar("08 ejemplo ordenable con IDs invertidos", ids(tarjetas), ["A3","A2","Z1"])
    comprobar("08 tercer criterio ID incorrecto", ids(tarjetas, agrega_id=True), ["A2","A3","Z1"])
    print(f"{len(CONTRASTES)} contrastes de diseño; ejecución .NET y observación de estudiantes pendientes.")


if __name__ == "__main__":
    main()
