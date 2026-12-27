# 17 · Rectifica tu solución

[← Volver a las prácticas](../capitulos/17-practicas-intermedias.md) · [Pistas](17-pistas.md)

No busques una copia exacta. Comprueba las reglas, las salidas y si tu función funciona también con una lista vacía.

## Reto 1 · Minutos de lectura

~~~python
def resumir(datos):
    total = 0
    invalidos = 0
    for texto in datos:
        try:
            minutos = int(texto)
        except ValueError:
            invalidos += 1
            continue
        if minutos <= 0:
            invalidos += 1
        else:
            total += minutos
    return total, invalidos

datos = ["20", "15", "tres", "-5", "0"]
total, invalidos = resumir(datos)
print("Total:", total)
print("Inválidos:", invalidos)
~~~

La excepción cuenta «tres» y continúa. La condición cuenta también -5 y 0, sin sumarlos. Los otros valores producen 35. Con una lista vacía los contadores iniciales se devuelven sin ninguna vuelta.

## Reto 2 · Materiales por categoría

~~~python
def agrupar(datos):
    grupos = {}
    vacios = 0
    for texto in datos:
        clave = texto.strip().lower()
        if clave:
            grupos[clave] = grupos.get(clave, 0) + 1
        else:
            vacios += 1
    return grupos, vacios

datos = [" Papel ", "tinta", "papel", "", "TINTA"]
grupos, vacios = agrupar(datos)
for clave in grupos:
    print(clave, grupos[clave])
print("Vacíos:", vacios)
~~~

El primer « Papel » crea una clave limpia y su segundo caso la incrementa. Cada texto vacío suma a un contador independiente. Un diccionario sin categorías no imprime grupos, pero sí los vacíos.

## Reto 3 · Pedidos de una actividad

~~~python
def revisar(lineas):
    validos = 0
    total = 0
    invalidos = 0
    for texto in lineas:
        try:
            cantidad = int(texto)
        except ValueError:
            invalidos += 1
            continue
        if cantidad <= 0:
            invalidos += 1
        else:
            validos += 1
            total += cantidad
    return validos, total, invalidos

try:
    with open("pedidos.txt", "r", encoding="utf-8") as archivo:
        validos, total, invalidos = revisar(archivo)
except (OSError, UnicodeError):
    print("No pude leer pedidos.txt")
else:
    print("Pedidos:", validos)
    print("Total:", total)
    print("Inválidos:", invalidos)
~~~

El `else` del `try` solo se ejecuta cuando su bloque termina sin excepción. Así una lectura que falla después de varias líneas no imprime totales parciales. El archivo vacío sí se puede abrir y produce ceros. 

Comprueba los doce casos de las tablas, incluye tus propios casos y explica las diferencias. Verificación: 12 de 12 procesos ejecutados en Linux con Python 3.12.16; Windows y macOS pendientes.


## Resultados de las tablas (consulta después de predecir)

### Reto 1

| Datos | Suma | Inválidos |
|---|---:|---:|
| `["20", "15", "tres", "-5", "0"]` | 35 | 3 |
| `["10", "5"]` | 15 | 0 |
| `[]` | 0 | 0 |
| `["mal", "7"]` | 7 | 1 |

### Reto 2

| Datos | Grupos | Vacíos |
|---|---|---:|
| Lista indicada | papel: 2, tinta: 2 | 1 |
| `["grapas", "GRAPAS"]` | grapas: 2 | 0 |
| `[" ", ""]` | ninguno | 2 |
| `[]` | ninguno | 0 |

### Reto 3

| Archivo de práctica | Pedidos | Total | Inválidos |
|---|---:|---:|---:|
| Ejemplo indicado | 2 | 5 | 2 |
| Dos líneas: 1 y 4 | 2 | 5 | 0 |
| Archivo vacío | 0 | 0 | 0 |
| No existe | No hay totales; muestra «No pude leer pedidos.txt» | | |

Si no coinciden, registra la primera discrepancia, comprueba la regla y repite el caso. La evidencia histórica sigue correspondiendo al código y casos originales, no a una observación de estudiantes.


**Comprobación para repetir sin ayuda:** El caso de minutos que contiene tres, -5 y 0 incrementa inválidos tres veces; el archivo de pedidos ausente no incrementa un contador ficticio. Repite con líneas 4, cero, 1 y -2, registra suma y motivos, luego retira únicamente el archivo de prueba.
