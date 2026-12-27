# Rectifica tu solución · Capítulo 10

[← Capítulo](../capitulos/10-lee-una-tabla-csv.md) · [Pistas](10-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Revisa préstamos

~~~python
import csv
bien = 0
mal = 0
with open('prestamos.csv', 'r', encoding='utf-8', newline='') as archivo:
    for fila in csv.reader(archivo):
        if len(fila) == 2 and fila[0] != '' and fila[1] != '':
            bien += 1
        else:
            mal += 1
print(bien, mal)
~~~

**Comparación:** 2 1; al añadir tres campos, 2 2; al añadir `"Historia, tomo 2",1`, 3 2.

## Intermedia · Suma cantidades

~~~python
import csv
total = 0
rechazos = 0
with open('comedor.csv', 'r', encoding='utf-8', newline='') as archivo:
    for fila in csv.reader(archivo):
        if len(fila) != 2 or fila[0].strip() == '':
            rechazos += 1
        else:
            try:
                cantidad = int(fila[1])
                if cantidad > 0:
                    total += cantidad
                else:
                    rechazos += 1
            except ValueError:
                rechazos += 1
print(total, rechazos)
~~~

**Comparación:** 6 4; archivo vacío 0 0. No convertir antes de comprobar evita IndexError.

## Difícil · Conserva un registro de revisión

~~~python
import csv
def resumen(nombre):
    estructura = 0
    invalidas = 0
    validas = 0
    with open(nombre, 'r', encoding='utf-8', newline='') as archivo:
        for fila in csv.reader(archivo):
            if len(fila) != 2 or fila[0].strip() == '':
                estructura += 1
            else:
                try:
                    cantidad = int(fila[1])
                    if cantidad < 0:
                        invalidas += 1
                    else:
                        validas += 1
                except ValueError:
                    invalidas += 1
    return estructura, invalidas, validas
try:
    print(resumen('libros.csv'))
except FileNotFoundError:
    print('Archivo ausente')
~~~

**Comparación:** (1, 1, 3); una fila de tres campos produce (2, 1, 3). El archivo ausente solo muestra el aviso.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 8 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Si una coma dentro de «Historia, tomo 2» se interpreta como otro campo, dividiste por todas las comas en lugar de usar csv.reader. Repite con "Papel, carta",2 y una fila Papel sin cantidad; distingue los grupos y mantén la entrada.
