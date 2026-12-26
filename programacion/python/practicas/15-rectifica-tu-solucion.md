# 15 · Rectifica tu solución

[← Volver a la práctica](../capitulos/15-construye-un-verificador-de-archivos-sencillo.md) · [Pistas](15-pistas.md)

Conserva ambas funciones y cambia la condición, el nombre y el mensaje de error.

~~~python
import sys

def contar(lineas):
    validas = 0
    invalidas = 0
    for linea in lineas:
        nombre = linea.strip()
        if len(nombre) == 4:
            validas += 1
        else:
            invalidas += 1
    return validas, invalidas

def principal():
    try:
        with open("etiquetas.txt", "r", encoding="utf-8") as archivo:
            validas, invalidas = contar(archivo)
    except (OSError, UnicodeError):
        print("No pude leer la lista de etiquetas.")
        return 2
    print("Válidas:", validas)
    print("Inválidas:", invalidas)
    if validas == 0 or invalidas > 0:
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(principal())
~~~

Guarda como `verificador.py` junto a `etiquetas.txt` en una carpeta nueva.

| Contenido (cada elemento en su línea) | Válidas | Inválidas | Estado |
|---|---:|---:|---:|
| AB12, ZX90, Q1, espacios y ABCDE | 2 | 3 | 1 |
| AB12 y ZX90 | 2 | 0 | 0 |
| Archivo vacío | 0 | 0 | 1 |
| Archivo inexistente | Sin totales | Sin totales | 2 |

Si obtienes tres válidas, puede que aceptes cualquier texto no vacío. Primero limpia, después mide. Cuatro caracteres no significan que una etiqueta exista en un inventario real.

Verificación: cuatro casos en procesos independientes con lectura simulada en Linux y cuatro ejecuciones adicionales desde archivos físicos; resultados y estados coincidieron.
