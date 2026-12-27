"""Prueba literal del repaso de Python 04 en archivos temporales.

No usa datos reales ni modifica el material. Ejecutar con Python 3.12+.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

RAIZ = Path(__file__).resolve().parent
CAPITULO = RAIZ.parent / "capitulos/04-toma-decisiones-con-if.md"
RECTIFICACION = RAIZ / "04-rectifica-tu-solucion.md"
ENTRADA = 'input("Vehículos: ")'


def bloque(ruta):
    candidatos = re.findall(r"~~~python\n(.*?)\n~~~", ruta.read_text(encoding="utf-8"), re.S)
    elegidos = [codigo for codigo in candidatos if ENTRADA in codigo]
    assert len(elegidos) == 1, ruta
    return elegidos[0]


def comprobar(codigo, cantidad, esperado):
    with tempfile.TemporaryDirectory() as carpeta:
        archivo = Path(carpeta) / "estacionamiento.py"
        archivo.write_text(codigo, encoding="utf-8")
        proceso = subprocess.run(
            [sys.executable, str(archivo)],
            cwd=carpeta,
            input=f"{cantidad}\n",
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert (proceso.returncode, proceso.stdout, proceso.stderr) == (
            0, "Vehículos: " + esperado + "\n", ""
        ), (cantidad, proceso.returncode, proceso.stdout, proceso.stderr)


def main():
    original = bloque(CAPITULO)
    corregido = bloque(RECTIFICACION)
    # La rectificación debe conservar todo salvo un operador.
    assert original.count("cantidad >= 4") == 1
    assert original.replace("cantidad >= 4", "cantidad > 4") == corregido
    minimo = "Debe entrar al menos un vehículo"
    maximo = "No se aceptan más de cuatro vehículos"
    esperados = {0: minimo, 1: "Total: 10 pesos", 4: "Total: 40 pesos", 5: maximo}
    diferencias = []
    for cantidad, objetivo in esperados.items():
        resultado_original = maximo if cantidad == 4 else objetivo
        comprobar(original, cantidad, resultado_original)
        comprobar(corregido, cantidad, objetivo)
        if resultado_original != objetivo:
            diferencias.append(cantidad)
        print(f"OK {cantidad}: original={resultado_original!r}; corregido={objetivo!r}")
    assert diferencias == [4], diferencias
    print(f"8 ejecuciones correctas; el defecto se detecta con 4. Python {sys.version.split()[0]}.")


if __name__ == "__main__":
    main()
