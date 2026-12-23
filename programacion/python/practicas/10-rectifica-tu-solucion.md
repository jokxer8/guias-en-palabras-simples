# Rectifica tu solución · Capítulo 10

[← Capítulo](../capitulos/10-lee-una-tabla-csv.md) · [Pistas](10-pistas.md)

Archivo `prestamos.csv`:

~~~csv
Atlas,1
Mapa,
Libro,5
~~~

~~~python
import csv

correctas = 0
incompletas = 0

with open("prestamos.csv", "r", encoding="utf-8", newline="") as archivo:
    lector = csv.reader(archivo)
    for fila in lector:
        if len(fila) == 2 and fila[0] != "" and fila[1] != "":
            correctas = correctas + 1
        else:
            incompletas = incompletas + 1

print("Correctas:", correctas)
print("Incompletas:", incompletas)
~~~

Resultado: dos correctas y una incompleta. La suma es tres. Si agregas `Diccionario,3,otra`, la salida será dos y dos porque hay tres campos en la última fila. Una coma entre comillas no separa campos: `"Historia, tomo 2",1` se interpretaría como dos campos y aumentaría el contador de correctas. La condición verifica estructura y ausencia de campos vacíos, no el valor numérico de los préstamos.
