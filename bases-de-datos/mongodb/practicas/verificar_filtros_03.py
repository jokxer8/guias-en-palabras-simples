"""Contraste de trazas en Python del ejercicio MongoDB 03.

Lee las fichas literales del modelo publicado y contrasta sus resultados
esperados y defectos razonables. No ejecuta mongosh ni certifica MongoDB.
"""
from pathlib import Path
import re

ruta = Path(__file__).resolve().parent
rectificacion = (ruta / "03-rectifica-tu-solucion.md").read_text(encoding="utf-8")
capitulo = (ruta.parent / "capitulos" / "03-filtra-documentos-y-proyecta-campos.md").read_text(encoding="utf-8")
esperadas = [
    (1, "Mapa", 50, True), (2, "Guía", 100, True),
    (3, "Atlas", 120, False), (4, "Revista", 130, True),
]
bloques = re.findall(r"db\.librosI\.insertMany\(\[(.*?)\]\)", rectificacion)
fichas = [
    (int(i), titulo, int(paginas), disponible == "true")
    for i, titulo, paginas, disponible in re.findall(
        r"\{_id:(\d+),titulo:'([^']+)',paginas:(\d+),disponible:(true|false)\}",
        ",".join(bloques),
    )
]
assert fichas == esperadas
for i, titulo, paginas, disponible in esperadas[:3]:
    assert f"{i}/{titulo}/{paginas}/{str(disponible).lower()}" in capitulo
assert "4/Revista/130/true" in capitulo
assert "db.librosI.find({paginas:{$gte:50,$lt:130},disponible:true},{_id:0,titulo:1})" in rectificacion
original = tuple(fichas)

def seleccion(regla):
    return [{"titulo": t} for _, t, p, d in fichas if regla(p, d)]

def titulos(*nombres):
    return [{"titulo": n} for n in nombres]

correcta = lambda paginas, disponible: 50 <= paginas < 130 and disponible
resultado = titulos("Mapa", "Guía")
assert seleccion(correcta) == resultado
mutaciones = [
    ("límite superior inclusivo", lambda p, d: 50 <= p <= 130 and d, titulos("Mapa", "Guía", "Revista")),
    ("sin disponibilidad", lambda p, d: 50 <= p < 130, titulos("Mapa", "Guía", "Atlas")),
    ("límite inferior estricto", lambda p, d: 50 < p < 130 and d, titulos("Guía")),
]
for nombre, filtro, esperado in mutaciones:
    assert seleccion(filtro) == esperado != resultado, nombre
    assert seleccion(correcta) == resultado, nombre
assert seleccion(lambda p, d: p >= 200) == []
assert tuple(fichas) == original and len(fichas) == 4
print("Datos y expresiones del modelo cotejados; 3 defectos diferenciados en traza Python. MongoDB no ejecutado.")
