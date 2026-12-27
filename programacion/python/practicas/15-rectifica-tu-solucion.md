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


## Rectificación de las actividades fácil y difícil

Fácil: tres líneas con nombres producen tres válidas, cero inválidas y estado 0; una línea de espacios produce cero válidas, una inválida y estado 1. Difícil: una lista legible con `AB12` y `ZZ99` pasa; con `Q1` sola, se rechaza; una lista vacía da cero y cero con estado 1; falta de archivo da diagnóstico sin totales y estado 2. Compara con el contrato y revisa nombre, ubicación y codificación antes de considerar cambios.

Las variantes especificadas se comprobaron en Linux mediante el [verificador de prácticas 13–18](../../../herramientas/verificar_python_13_18.py). Consulta el estado y el alcance exacto en el capítulo; la observación pedagógica permanece pendiente.


**Comprobación para repetir sin ayuda:** Con etiquetas de cuatro caracteres, A12 invalida la regla aunque el archivo se abra correctamente. Un archivo sin bytes puede leerse y no equivale a ausencia; repite con AB12 y con un nombre inexistente, compara conteos y estado sin cambiar estas fuentes.
