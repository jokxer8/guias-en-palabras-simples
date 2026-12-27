# 18 · Rectifica tu solución

[← Volver a la práctica](../capitulos/18-practicas-avanzadas.md) · [Pistas](18-pistas.md)

Compara primero las reglas y los resultados. Tu código puede ser diferente.

## verificador.py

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
    codigos = []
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
        if codigo in codigos:
            errores.append({"registro": numero, "motivo": "duplicado"})
            continue
        codigos.append(codigo)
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

Cada `continue` impide que una fila rechazada sume al inventario. No añadimos un código hasta haber superado las comprobaciones. El resultado mixto tiene dos filas válidas y cinco inválidas, y un total de 3 + 5 = 8. Un rechazo de fila produce estado 1, un fallo del lector produce estado 2, sin informes parciales.

## test_verificador.py

~~~python
import csv
import unittest
from io import StringIO
from verificador import revisar

class Pruebas(unittest.TestCase):
    def test_validas(self):
        archivo = StringIO("codigo,cantidad\nA01,3\nB02,5\n")
        resultado = revisar(archivo)
        self.assertEqual(resultado, {
            "validas": 2, "invalidas": 0, "total": 8, "errores": []
        })

    def test_duplicado(self):
        archivo = StringIO("codigo,cantidad\nA01,3\nA01,8\n")
        resultado = revisar(archivo)
        self.assertEqual(resultado["total"], 3)
        self.assertEqual(resultado["errores"], [
            {"registro": 3, "motivo": "duplicado"}
        ])

    def test_cantidades(self):
        archivo = StringIO("codigo,cantidad\nA01,cero\nA01,3\nB02,0\n")
        resultado = revisar(archivo)
        self.assertEqual(resultado["validas"], 1)
        self.assertEqual(resultado["total"], 3)
        self.assertEqual(resultado["invalidas"], 2)

    def test_encabezado(self):
        archivo = StringIO("id,cantidad\nA01,3\n")
        self.assertRaises(ValueError, revisar, archivo)

    def test_csv_incompleto(self):
        archivo = StringIO('codigo,cantidad\n"A01,3\n')
        self.assertRaises(csv.Error, revisar, archivo)
~~~

El texto entre comillas simples se usa para que la comilla doble de CSV forme parte del contenido, sin cerrar la cadena Python. El caso de cantidades demuestra que un código inicialmente rechazado todavía puede aceptarse más tarde. Las pruebas no llaman a `principal` porque importan `revisar`; comprueban la regla. Para verificar el programa completo, ejecuta los siete casos físicos de la tabla, consulta el estado y guarda las salidas. Si cambia la regla de duplicados, cambia primero su caso de prueba.

Verificación: cinco pruebas unitarias y diez ejecuciones físicas de la aplicación pasaron en Linux con Python 3.12.16. Se comprobó la repetición del caso mixto y la conservación exacta de los archivos CSV; Windows y macOS pendientes. Comprueba los resultados en tu propio entorno.
