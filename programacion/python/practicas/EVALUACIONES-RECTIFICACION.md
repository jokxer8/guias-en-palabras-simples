# Evaluaciones acumulativas · Rectificación

[Volver a los encargos](../EVALUACIONES-ACUMULATIVAS.md). Consulta solo después de intentar. No hay una única solución válida; comprueba el contrato.

<a id="evaluacion-a"></a>

## A

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-a).


~~~python
cantidad = int(input("Fichas: "))
if cantidad < 1:
    print("Cantidad insuficiente")
elif cantidad > 6:
    print("Cantidad excedida")
else:
    print("Total:", cantidad * 7)
~~~

-1 y 0: insuficiente; 1: 7; 3: 21; 6: 42; 7: excedida. No se manejan entradas no enteras por el alcance del módulo. Cambiar >6 por >=6 rechaza 6 aunque sea válido; el caso de frontera demuestra el defecto. Una decisión que admita solo 1 y 6 supera las anteriores pruebas sin valor interior, pero no calcula 21 para 3. Conservar <1 y >6 separa los tres caminos.

**Segunda oportunidad:** con precio 9 y rango 2–4, usa <2 y >4, sin alterar la estructura.

~~~python
cantidad = int(input("Fichas: "))
if cantidad < 2:
    print("Cantidad insuficiente")
elif cantidad > 4:
    print("Cantidad excedida")
else:
    print("Total:", cantidad * 9)
~~~

Para 1 hay aviso inferior; 2 da 18; 3 da 27; 4 da 36; 5 da aviso superior. Si únicamente pruebas los extremos, una solución que rechaza 3 puede parecer correcta. Corrige y repite con los cinco datos antes de declarar autonomía.

<a id="evaluacion-b"></a>

## B

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-b).


~~~python
def revisar(cantidades):
    activos = 0
    total = 0
    for cantidad in cantidades:
        if cantidad > 0:
            activos += 1
            total += cantidad
    return activos, total

activos, total = revisar([3, 0, 5, 2])
informe = "Activos: " + str(activos) + "\nTotal: " + str(total)
with open("informe.txt", "w", encoding="utf-8") as archivo:
    archivo.write(informe)
with open("informe.txt", "r", encoding="utf-8") as archivo:
    print(archivo.read())
~~~

Tres salones y diez equipos; vacía o solo ceros: cero y cero. Al sustituir 5 por 7 son tres activos y doce equipos; con [0,2,0,2] son dos activos y cuatro equipos. Sin la condición >0 se contarán cuatro salones activos en el último caso. Ese fallo muestra por qué no basta comprobar solo una lista sin ceros. Usa una carpeta desechable propia: el modo w reemplaza el archivo de ejemplo.

<a id="evaluacion-c"></a>

## C

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-c).


Una implementación posible, `reglas.py`:

~~~python
def cantidad_valida(fila):
    if len(fila) != 2 or not fila[0].strip():
        return 0
    try:
        cantidad = int(fila[1])
        if cantidad > 0:
            return cantidad
    except ValueError:
        return 0
    return 0
~~~

`informe.py`:

~~~python
import csv
import json
from reglas import cantidad_valida

try:
    aceptados = 0
    rechazados = 0
    total = 0
    with open("taller.csv", "r", encoding="utf-8", newline="") as origen:
        for fila in csv.reader(origen):
            cantidad = cantidad_valida(fila)
            if cantidad > 0:
                aceptados += 1
                total += cantidad
            else:
                rechazados += 1
except (OSError, UnicodeError, csv.Error):
    print("No pude revisar el origen")
else:
    try:
        with open("informe.json", "x", encoding="utf-8") as destino:
            json.dump({"aceptados": aceptados, "rechazados": rechazados,
                       "total": total}, destino, ensure_ascii=False)
        print("Informe generado")
    except OSError:
        print("No se pudo crear el informe")
~~~

Caso inicial: 2 aceptados, 3 rechazados, total 6. Vacío: tres ceros y documento válido. Ausente o ilegible: aviso y no informe nuevo. La variante con nombre entre comillas y coma interna acepta un pedido de 3 y rechaza la fila que contiene solo espacios en el nombre. Si ya existe el informe, el modo x impide sobrescribir; la cadena «conservar» debe permanecer idéntica. Tras una conversión inválida se retorna cero. El retorno de cero es aquí una señal de rechazo, no una cantidad válida porque solo se admiten positivos. Importar reglas.py no ejecuta el informe: solo define la función. No comprueba reglas de productos existentes. En el modelo, csv.reader informa determinados errores de análisis según su modo; no exige strict=True todavía, que se explica en 18.

<a id="evaluacion-d"></a>

## D

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d).


Una solución reutiliza la función y principal del [capítulo 18](18-rectifica-tu-solucion.md) con la condición de duplicidad retirada. Guarda como `verificador.py`:

~~~python
import csv
import json
import sys

def revisar(archivo):
    lector = csv.reader(archivo, strict=True)
    if next(lector, None) != ["codigo", "cantidad"]:
        raise ValueError("encabezado")
    validas = 0
    total = 0
    errores = []
    numero = 1
    for fila in lector:
        numero += 1
        if len(fila) != 2:
            errores.append({"registro": numero, "motivo": "estructura"})
            continue
        codigo = fila[0].strip()
        if not codigo:
            errores.append({"registro": numero, "motivo": "codigo"})
            continue
        try:
            cantidad = int(fila[1])
        except ValueError:
            errores.append({"registro": numero, "motivo": "cantidad"})
            continue
        if cantidad <= 0:
            errores.append({"registro": numero, "motivo": "cantidad"})
            continue
        validas += 1
        total += cantidad
    return {
        "validas": validas,
        "invalidas": len(errores),
        "total": total,
        "errores": errores
    }

def principal():
    try:
        with open("inventario.csv", "r", encoding="utf-8", newline="") as archivo:
            informe = revisar(archivo)
    except (OSError, UnicodeError, csv.Error, ValueError):
        print(json.dumps({"error": "No pude verificar el CSV"},
                         ensure_ascii=False, indent=2))
        return 2
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    if informe["validas"] == 0 or informe["invalidas"] > 0:
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(principal())
~~~

### Pruebas unitarias e integración

Guarda el bloque siguiente como `test_verificador.py`, junto a `verificador.py`. Los primeros métodos son unitarios: prueban `revisar` con texto en memoria y un diccionario esperado. Los de `Integracion` son una **herramienta auxiliar preparada** para comprobar el programa completo. Puedes hacer la integración manualmente con los mismos casos del enunciado y el comando del capítulo 18; no se exige conocer la automatización del lanzador.

Antes de leer el código auxiliar, identifica sus tres piezas: `Path` representa rutas y permite escribir o leer bytes idénticos; `TemporaryDirectory()` crea una carpeta que se borra al salir del bloque; `subprocess.run` inicia el intérprete indicado por `sys.executable`, espera como máximo 10 segundos y devuelve salida, errores y estado. `cwd` es la carpeta de trabajo del programa lanzado. `capture_output=True` guarda la salida; `encoding="utf-8"` la convierte en texto. `json.loads` convierte ese texto JSON a datos para compararlos. `__file__` identifica este archivo de pruebas; `resolve()` obtiene la ruta completa y `with_name` selecciona su vecino `verificador.py`. `write_bytes` y `read_bytes` comparan el contenido físico, no solo su apariencia. `repetir=False` indica que normalmente se hace una ejecución; al pedir `True`, se repite para comprobar el informe idéntico.

~~~python
import unittest
from io import StringIO
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from verificador import revisar

# Pruebas unitarias: no abren el CSV físico.
class Pruebas(unittest.TestCase):
    def test_repetidos_validos(self):
        informe = revisar(StringIO("codigo,cantidad\nA01,2\nA01,3\n"))
        self.assertEqual(informe, {"validas": 2, "invalidas": 0, "total": 5, "errores": []})

    def test_codigo_vacio_mixto(self):
        informe = revisar(StringIO("codigo,cantidad\nA,3\n,4\n"))
        self.assertEqual(informe, {"validas": 1, "invalidas": 1, "total": 3,
                                 "errores": [{"registro": 3, "motivo": "codigo"}]})

    def test_codigo_solo_espacios(self):
        informe = revisar(StringIO("codigo,cantidad\nA,3\n   ,4\n"))
        self.assertEqual(informe, {"validas": 1, "invalidas": 1, "total": 3,
                                 "errores": [{"registro": 3, "motivo": "codigo"}]})

    def test_cantidades(self):
        informe = revisar(StringIO("codigo,cantidad\nB,-1\nC,0\nD,2.5\nE,mal\n"))
        self.assertEqual(informe, {"validas": 0, "invalidas": 4, "total": 0,
                                 "errores": [{"registro": 2, "motivo": "cantidad"},
                                             {"registro": 3, "motivo": "cantidad"},
                                             {"registro": 4, "motivo": "cantidad"},
                                             {"registro": 5, "motivo": "cantidad"}]})

    def test_forma(self):
        informe = revisar(StringIO("codigo,cantidad\nF\nG,2,extra\n"))
        self.assertEqual(informe, {"validas": 0, "invalidas": 2, "total": 0,
                                 "errores": [{"registro": 2, "motivo": "estructura"},
                                             {"registro": 3, "motivo": "estructura"}]})

    def test_limites(self):
        informe = revisar(StringIO("codigo,cantidad\nB02,0\nC03\n"))
        self.assertEqual(informe, {"validas": 0, "invalidas": 2, "total": 0,
                                 "errores": [{"registro": 2, "motivo": "cantidad"},
                                             {"registro": 3, "motivo": "estructura"}]})

    def test_mixto(self):
        informe = revisar(StringIO("codigo,cantidad\nH,2\nH,5\n,3\nI,0\nJ\nK,1,extra\n"))
        self.assertEqual(informe, {"validas": 2, "invalidas": 4, "total": 7,
                                 "errores": [{"registro": 4, "motivo": "codigo"},
                                             {"registro": 5, "motivo": "cantidad"},
                                             {"registro": 6, "motivo": "estructura"},
                                             {"registro": 7, "motivo": "estructura"}]})

    def test_solo_encabezado(self):
        self.assertEqual(revisar(StringIO("codigo,cantidad\n")),
                         {"validas": 0, "invalidas": 0, "total": 0, "errores": []})

    def test_encabezado(self):
        self.assertRaises(ValueError, revisar, StringIO("id,cantidad\nA,2\n"))

    def test_archivo_sin_encabezado(self):
        self.assertRaises(ValueError, revisar, StringIO(""))

    def test_csv_truncado(self):
        self.assertRaises(csv.Error, revisar, StringIO('codigo,cantidad\nA,2\n"B,3\n'))


# Pruebas de integración: ejecutan el programa entero desde carpetas nuevas.
class Integracion(unittest.TestCase):
    def comprobar(self, datos, estado, informe, repetir=False):
        programa = Path(__file__).resolve().with_name("verificador.py")
        with tempfile.TemporaryDirectory() as carpeta:
            origen = Path(carpeta) / "inventario.csv"
            if datos is not None:
                origen.write_bytes(datos)
            resultado = subprocess.run([sys.executable, "-B", str(programa)],
                                      cwd=carpeta, capture_output=True,
                                      encoding="utf-8", timeout=10)
            self.assertEqual(resultado.returncode, estado)
            self.assertEqual(json.loads(resultado.stdout), informe)
            self.assertEqual(resultado.stderr, "")
            if datos is None:
                self.assertEqual(origen.exists(), False)
            else:
                self.assertEqual(origen.read_bytes(), datos)
            if repetir:
                otra = subprocess.run([sys.executable, "-B", str(programa)],
                                      cwd=carpeta, capture_output=True,
                                      encoding="utf-8", timeout=10)
                self.assertEqual(otra.returncode, estado)
                self.assertEqual(otra.stdout, resultado.stdout)
                self.assertEqual(otra.stderr, "")
                self.assertEqual(origen.read_bytes(), datos)

    def test_repetidos_validos(self):
        self.comprobar(b"codigo,cantidad\nA01,2\nA01,3\n", 0,
                       {"validas": 2, "invalidas": 0, "total": 5, "errores": []})

    def test_codigo_vacio_mixto(self):
        self.comprobar(b"codigo,cantidad\nA,3\n,4\n", 1,
                       {"validas": 1, "invalidas": 1, "total": 3,
                        "errores": [{"registro": 3, "motivo": "codigo"}]})

    def test_codigo_solo_espacios(self):
        self.comprobar(b"codigo,cantidad\nA,3\n   ,4\n", 1,
                       {"validas": 1, "invalidas": 1, "total": 3,
                        "errores": [{"registro": 3, "motivo": "codigo"}]})

    def test_cantidades(self):
        self.comprobar(b"codigo,cantidad\nB,-1\nC,0\nD,2.5\nE,mal\n", 1,
                       {"validas": 0, "invalidas": 4, "total": 0,
                        "errores": [{"registro": 2, "motivo": "cantidad"},
                                    {"registro": 3, "motivo": "cantidad"},
                                    {"registro": 4, "motivo": "cantidad"},
                                    {"registro": 5, "motivo": "cantidad"}]})

    def test_forma(self):
        self.comprobar(b"codigo,cantidad\nF\nG,2,extra\n", 1,
                       {"validas": 0, "invalidas": 2, "total": 0,
                        "errores": [{"registro": 2, "motivo": "estructura"},
                                    {"registro": 3, "motivo": "estructura"}]})

    def test_mixto_repetible(self):
        self.comprobar(b"codigo,cantidad\nH,2\nH,5\n,3\nI,0\nJ\nK,1,extra\n",
                       1, {"validas": 2, "invalidas": 4, "total": 7,
                           "errores": [{"registro": 4, "motivo": "codigo"},
                                       {"registro": 5, "motivo": "cantidad"},
                                       {"registro": 6, "motivo": "estructura"},
                                       {"registro": 7, "motivo": "estructura"}]}, True)

    def test_solo_encabezado(self):
        self.comprobar(b"codigo,cantidad\n", 1,
                       {"validas": 0, "invalidas": 0, "total": 0, "errores": []})

    def test_encabezado_incorrecto(self):
        self.comprobar(b"id,cantidad\nA,2\n", 2,
                       {"error": "No pude verificar el CSV"})

    def test_archivo_vacio(self):
        self.comprobar(b"", 2, {"error": "No pude verificar el CSV"})

    def test_archivo_ausente(self):
        self.comprobar(None, 2, {"error": "No pude verificar el CSV"})

    def test_csv_truncado(self):
        self.comprobar(b'codigo,cantidad\nA,2\n"B,3\n', 2,
                       {"error": "No pude verificar el CSV"})

    def test_codificacion_invalida(self):
        self.comprobar(b"codigo,cantidad\nA,2\n" + bytes([255]), 2,
                       {"error": "No pude verificar el CSV"})

    def test_codificacion_tardia(self):
        # Más de 8192 bytes válidos antes del byte inválido; permite leer registros previos.
        self.comprobar(b"codigo,cantidad\n" + b"R,1\n" * 4096 + bytes([255]), 2,
                       {"error": "No pude verificar el CSV"})
~~~

Ejecuta `python3 -B -m unittest -v test_verificador` en Linux/macOS o `py -B -m unittest -v test_verificador` en Windows con iniciador. Separa los métodos unitarios (clase Pruebas) de los integradores (clase Integracion). Los dos tipos son complementarios: un error en la selección del estado del proceso puede no afectar ninguna prueba de la función.

| Caso | Válidas / inválidas / total | Estado | Primer motivo por registro rechazado |
|---|---|---:|---|
| Repetidos | 2 / 0 / 5 | 0 | Ninguno |
| Código vacío | 1 / 1 / 3 | 1 | 3: codigo |
| Solo espacios | 1 / 1 / 3 | 1 | 3: codigo |
| Cantidades | 0 / 4 / 0 | 1 | 2, 3, 4, 5: cantidad |
| Forma | 0 / 2 / 0 | 1 | 2, 3: estructura |
| Mixto | 2 / 4 / 7 | 1 | 4: codigo; 5: cantidad; 6, 7: estructura |
| Solo encabezado | 0 / 0 / 0 | 1 | Ninguno |
| Encabezado incorrecto, archivo vacío, ausente, CSV truncado y UTF-8 inválido | Sin totales, solo objeto de error | 2 | No se devuelve informe parcial |

En el caso mixto A,3 / ,4, omitir `if not codigo` produce un total de 7 en vez de 3. La prueba de la función detecta la fila aceptada indebidamente y comprueba la posición del rechazo. Si solo se comprueba si hay al menos una fila válida, el programa puede devolver 0 y aparentar éxito aunque haya una inválida; la prueba de integración comprueba el estado 1 además del informe. Para una decisión que aún descarta duplicados, A01,2/A01,3 detecta la pérdida de una fila válida. El caso con CSV truncado después de una fila válida y el de UTF-8 inválido con un prefijo suficientemente largo examinan que no se emitan totales parciales. Ninguna de estas pruebas altera el archivo real.

**Reintento independiente:** Q1,2 / Q1,4 / Q2,0 / Q3 debajo del encabezado. Escribe tú la expectativa y una prueba separada, compara el informe y estado; conserva el origen y repite. Si falta una regla, corrige una sola condición, demuestra el fallo que la delató y restaura la comprobación.

<a id="validacion-tecnica"></a>

## Validación técnica (consulta después del intento)

Estas evaluaciones no han sido observadas en estudiantes. Corte histórico del 27/12/2026: se comprobaron 27 procesos en Linux (5 A, 3 B, 7 C, 12 D) y tres pruebas unitarias de D. En el corte 3.1 se obtuvieron 56 comprobaciones, con cuatro mutaciones detectadas y tres unitarias de D. Son mediciones históricas, no la cobertura actual. Quedan pendientes otras variantes, Windows/macOS y observación pedagógica.

**Contraprueba adicional (27/12/2026):** [verificador de auditoría](verificar_auditoria_4.py) extrae los modelos literales. En Linux, Python 3.12.16, se ejecutaron 22 procesos del módulo A (11 casos de los modelos válidos y 11 de las dos variantes defectuosas); ambas variantes pasan los antiguos casos de frontera, pero fallan con el valor interior de 3. Se contrastaron las tres filas de cinco comparaciones del capítulo 04. El módulo D superó 11 pruebas unitarias y 13 pruebas de integración, incluyendo 14 procesos físicos (el mixto se repite) por suite; se restauró el modelo tras las mutaciones y volvió a superar las 24 pruebas. Quince defectos controlados de D fueron detectados por pruebas específicas (código vacío/blanco, cero/negativo/no entero, campos de más y de menos, repetidos, éxito mixto, encabezado, CSV truncado, total parcial, fuente alterada, estado sin datos y estado ante error). No se suman las ejecuciones de regresión históricas como casos nuevos.
