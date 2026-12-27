"""Tercera auditoría: contrapruebas literales de los módulos A y D.
Sin datos reales ni instalaciones. Los resultados pertenecen a estos casos.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
RECT = HERE / "EVALUACIONES-RECTIFICACION.md"
CAP = HERE.parent / "capitulos/04-toma-decisiones-con-if.md"


def bloques(texto):
    return re.findall(r"~~~python\n(.*?)\n~~~", texto, re.S)


def reemplaza(codigo, antes, despues):
    assert codigo.count(antes) == 1, antes
    return codigo.replace(antes, despues, 1)


def ejecutar_a(codigo, n):
    with tempfile.TemporaryDirectory() as carpeta:
        p = Path(carpeta) / "fichas.py"
        p.write_text(codigo, encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(p)], cwd=carpeta,
                           input=f"{n}\n", capture_output=True,
                           encoding="utf-8", timeout=10)
        assert r.returncode == 0 and not r.stderr, r
        assert r.stdout.startswith("Fichas: "), r.stdout
        return r.stdout.removeprefix("Fichas: ").strip()


def ejecutar_suite(codigo, pruebas):
    with tempfile.TemporaryDirectory() as carpeta:
        p = Path(carpeta)
        (p / "verificador.py").write_text(codigo, encoding="utf-8")
        (p / "test_verificador.py").write_text(pruebas, encoding="utf-8")
        return subprocess.run([sys.executable, "-B", "-m", "unittest", "-v", "test_verificador"],
                              cwd=p, capture_output=True, encoding="utf-8", timeout=30)


def main():
    a, a2, _, _, _, d, pruebas = bloques(RECT.read_text(encoding="utf-8"))
    total_a = 0
    for codigo, nombre, inferior, superior, precio, entradas in [
        (a, "A", 1, 6, 7, (-1, 0, 1, 3, 6, 7)),
        (a2, "A segunda oportunidad", 2, 4, 9, (1, 2, 3, 4, 5)),
    ]:
        # Esperanza independiente de código; se distingue total válido de avisos.
        objetivo = {n: ("Cantidad insuficiente" if n < inferior else
                        ("Cantidad excedida" if n > superior else f"Total: {n * precio}"))
                    for n in entradas}
        assert objetivo[3] == ("Total: 21" if precio == 7 else "Total: 27")
        mutant = reemplaza(codigo, f'    print("Total:", cantidad * {precio})',
                            f'    if cantidad == {inferior} or cantidad == {superior}:\n'
                            f'        print("Total:", cantidad * {precio})\n'
                            '    else:\n        print("Cantidad excedida")')
        diferencias = []
        for n, esperado in objetivo.items():
            assert ejecutar_a(codigo, n) == esperado, (nombre, n)
            obt = ejecutar_a(mutant, n)
            if obt != esperado:
                diferencias.append(n)
            total_a += 2
        assert diferencias == [3], (nombre, diferencias)
        print(f"OK {nombre}: modelo correcto, mutante extremos solo falla con {diferencias}; "
              f"{len(entradas) * 2} ejecuciones")

    # Comparación estricta no es negación: casos de igualdad incluidos.
    tabla = [(7, True, False, False, True, False),
             (8, False, False, True, True, True),
             (9, False, True, False, False, True)]
    for n, *esperado in tabla:
        actual = [n < 8, n > 8, n == 8, n <= 8, n >= 8]
        assert actual == esperado, (n, actual)
    print("OK explicación 04: tres filas de cinco comparaciones")

    normal = ejecutar_suite(d, pruebas)
    assert normal.returncode == 0 and "Ran 24 tests" in normal.stderr and "OK" in normal.stderr, normal.stderr
    print("OK D: 11 unitarias y 13 integraciones (14 procesos invocados; mixto se repite)")

    duplicados = reemplaza(d, "    validas = 0", "    codigos = []\n    validas = 0")
    duplicados = reemplaza(duplicados, "        validas += 1",
                          '        if codigo in codigos:\n'
                          '            errores.append({"registro": numero, "motivo": "duplicado"})\n'
                          '            continue\n'
                          '        codigos.append(codigo)\n        validas += 1')
    incompleta = reemplaza(d, "        if len(fila) != 2:",
                           '        if len(fila) == 1:\n            fila.append("1")\n        if len(fila) != 2:')
    no_parciales = reemplaza(d, '{"error": "No pude verificar el CSV"}',
                             '{"error": "No pude verificar el CSV", "total": 0}')
    cambia_origen = reemplaza(d, '"r", encoding="utf-8"', '"r+", encoding="utf-8"')
    cambia_origen = reemplaza(cambia_origen, "            informe = revisar(archivo)",
                              '            informe = revisar(archivo)\n            archivo.write("alterado")')
    mutantes = [
        ("acepta códigos vacíos", reemplaza(d, "if not codigo:", "if False:"), "test_codigo_vacio_mixto", "Pruebas"),
        ("no limpia espacios", reemplaza(d, "fila[0].strip()", "fila[0]"), "test_codigo_solo_espacios", "Pruebas"),
        ("acepta cero", reemplaza(d, "cantidad <= 0", "cantidad < 0"), "test_cantidades", "Pruebas"),
        ("acepta negativo", reemplaza(d, "cantidad <= 0", "cantidad == 0"), "test_cantidades", "Pruebas"),
        ("trunca no entero", reemplaza(d, "int(fila[1])", "int(float(fila[1]))"), "test_cantidades", "Pruebas"),
        ("acepta campo adicional", reemplaza(d, "len(fila) != 2", "len(fila) < 2"), "test_forma", "Pruebas"),
        ("rellena campo ausente", incompleta, "test_forma", "Pruebas"),
        ("descarta repetidos válidos", duplicados, "test_repetidos_validos", "Pruebas"),
        ("informa éxito mixto", reemplaza(d, ' or informe["invalidas"] > 0', ''), "test_codigo_vacio_mixto", "Integracion"),
        ("ignora encabezado", reemplaza(d, 'if next(lector, None) != ["codigo", "cantidad"]:', 'if next(lector, None) and False:'), "test_encabezado", "Pruebas"),
        ("acepta CSV truncado", reemplaza(d, "strict=True", "strict=False"), "test_csv_truncado", "Pruebas"),
        ("emite total ante error de lectura", no_parciales, "test_codificacion_tardia", "Integracion"),
        ("modifica archivo original", cambia_origen, "test_repetidos_validos", "Integracion"),
        ("éxito sin datos", reemplaza(d, 'informe["validas"] == 0 or ', ''), "test_solo_encabezado", "Integracion"),
        ("estado incorrecto de error", reemplaza(d, "return 2", "return 1"), "test_archivo_ausente", "Integracion"),
    ]
    for nombre, mutante, prueba, clase in mutantes:
        resultado = ejecutar_suite(mutante, pruebas)
        # No basta que termine no cero: debe fallar una prueba prevista, no fallar importación.
        assert resultado.returncode == 1 and "Ran 24 tests" in resultado.stderr, (nombre, resultado.stderr)
        patron = rf"^(?:FAIL|ERROR): {prueba} \(test_verificador\.{clase}\."
        assert re.search(patron, resultado.stderr, re.M), (nombre, resultado.stderr)
        print(f"OK mutante D: {nombre} detectado por {clase}.{prueba}")
    restaurado = ejecutar_suite(d, pruebas)
    assert restaurado.returncode == 0 and "Ran 24 tests" in restaurado.stderr, restaurado.stderr
    print(f"{total_a} procesos A, tres filas de comparaciones; "
          f"24 pruebas D correctas y repetidas tras mutaciones; "
          f"{len(mutantes)} variantes D y 2 A detectadas. Python {sys.version.split()[0]}.")


if __name__ == "__main__":
    main()
