# Rectifica tu solución · Capítulo 11

[← Volver al capítulo](../capitulos/11-guarda-datos-en-json.md) · [Pistas](11-pistas.md)

En una carpeta desechable, guarda los dos archivos de Python con nombres diferentes. Conserva cualquier documento anterior.

## Guardar

~~~python
import json

estantes = [{"nombre": "Historia", "libros": 8},
            {"nombre": "Ciencia", "libros": 5}]

with open("estantes.json", "x", encoding="utf-8") as archivo:
    json.dump(estantes, archivo, ensure_ascii=False, indent=2)
~~~

## Leer

~~~python
import json

try:
    with open("estantes.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    if isinstance(datos, list):
        print("Estantes:", len(datos))
    else:
        print("Se esperaba una lista.")
except json.JSONDecodeError:
    print("El documento no es JSON válido.")
except FileNotFoundError:
    print("No encontré estantes.json.")
~~~

El resultado inicial es `Estantes: 2`, aunque los libros suman 13. Cambia el archivo de prueba por `[]`: `Estantes: 0`. Con `[` debe aparecer el aviso de JSON inválido; con `{}`, el de tipo incorrecto. No cuentes un documento incompleto como cero. Repite la primera ejecución para reconocer el error de archivo existente, sin borrar copias.

Comprueba que puedes explicar la diferencia entre dump, load y len, además de la función de las comas y los dos puntos.
