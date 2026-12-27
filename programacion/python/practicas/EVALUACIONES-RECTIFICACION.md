# Evaluaciones acumulativas · Rectificación

[Volver a los encargos](../EVALUACIONES-ACUMULATIVAS.md). Consulta solo después de intentar. No hay una única solución válida; comprueba el contrato.

<a id="evaluacion-a"></a>

## A

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-a).


<details><summary>Pista conceptual</summary>Usa el límite inferior y superior antes del cálculo.</details>
<details><summary>Pregunta</summary>Qué pasa si la cantidad está justo en 1 o 6?</details>
<details><summary>Organiza</summary>Separa entrada, decisión y mensaje.</details>
<details><summary>Estructura parcial</summary>Si es menor a uno, avisa; si no, decide si excede seis; si no, calcula.</details>

~~~python
cantidad = int(input("Fichas: "))
if cantidad < 1:
    print("Cantidad insuficiente")
elif cantidad > 6:
    print("Cantidad excedida")
else:
    print("Total:", cantidad * 7)
~~~

-1 y 0: insuficiente; 1: 7; 6: 42; 7: excedida. No se manejan entradas no enteras por el alcance del módulo. La mutación >=6 debe rechazar 6 aunque sigue siendo válido: el caso de frontera detecta la omisión. Conservar <1 y >6 separa exactamente los tres caminos. Repite con precio 9 y límites 2–4 si necesitaste la solución.

<a id="evaluacion-b"></a>

## B

[Regresa al encargo](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-b).


<details><summary>Pista conceptual</summary>Separa cantidad de salones activos y total de equipos.</details>
<details><summary>Pregunta</summary>Qué deben devolver los contadores si no hay elementos?</details>
<details><summary>Organiza</summary>Inicializa contadores, recorre, devuelve y escribe.</details>
<details><summary>Estructura parcial</summary>Solo si el dato es mayor a cero, incrementa ambos contadores de forma distinta.</details>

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


<details><summary>Pista conceptual</summary>Valida forma antes de convertir valores.</details>
<details><summary>Pregunta</summary>Qué diferencia un archivo válido sin registros de uno no legible?</details>
<details><summary>Organiza</summary>Regla en módulo propio; lector y escritor fuera del módulo.</details>
<details><summary>Estructura parcial</summary>Devuelve cantidad o cero para rechazo; el contador cuenta por separado. Solo crea el informe si la lectura fue posible.</details>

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


<details><summary>Pista conceptual</summary>No confundas registro repetido con registro inválido: el contrato cambió.</details>
<details><summary>Pregunta</summary>Qué prueba distingue una implementación que descarta duplicados de una que suma ambos?</details>
<details><summary>Organiza</summary>Conserva encabezado, forma, código, cantidad, diagnóstico de lectura y estados; elimina solamente la condición de duplicidad.</details>
<details><summary>Estructura parcial</summary>Después de validar el código y la cantidad, suma y cuenta. El informe sigue registrando el primer motivo de rechazo de una fila.</details>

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

Guarda estas pruebas de la regla como `test_verificador.py`:

~~~python
import unittest
from io import StringIO
from verificador import revisar

class Pruebas(unittest.TestCase):
    def test_repetidos_validos(self):
        informe = revisar(StringIO("codigo,cantidad\nA01,2\nA01,3\n"))
        self.assertEqual(informe, {"validas": 2, "invalidas": 0, "total": 5, "errores": []})

    def test_limites(self):
        informe = revisar(StringIO("codigo,cantidad\nB02,0\nC03\n"))
        self.assertEqual(informe["errores"], [{"registro": 2, "motivo": "cantidad"}, {"registro": 3, "motivo": "estructura"}])

    def test_encabezado(self):
        self.assertRaises(ValueError, revisar, StringIO("id,cantidad\n"))
~~~

Ejecuta las pruebas como en el capítulo 18. Para `A01,2` y `A01,3`, ambas filas se aceptan: total 5, estado 0. Una fila de dato negativo o no entero se rechaza; sin filas tras encabezado estado 1; lectura imposible o codificación inválida estado 2, sin total parcial. Vuelve a ejecutar los casos físicos del contrato; un encabezado id,cantidad y una fila con comillas sin cierre dejan estado 2 sin totales, incluso si hubo una fila válida antes. El informe repetido debe coincidir byte a byte y el CSV debe mantenerse idéntico. Si el alumno entregó una solución que aún considera duplicado un rechazo, la nueva prueba lo detecta.

Estas evaluaciones no han sido observadas en estudiantes. El 27/12/2026 se comprobaron 27 procesos en Linux (5 A, 3 B, 7 C, 12 D) y tres pruebas unitarias de D. Incluye repetibilidad, archivos intactos, ausencia y UTF-8 inválido. Quedan pendientes otras variantes, Windows/macOS y observación pedagógica.
