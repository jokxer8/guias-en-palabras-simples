# Rectifica tu solución · Python 03

[← Volver a la práctica](../capitulos/03-pide-un-dato-y-conviertelo.md) · [Pistas](./03-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Paquetes de lápices

~~~python
respuesta = input("Cuantos paquetes tienes? ")
paquetes = int(respuesta)
lapices = paquetes * 6
print("Lapices:", lapices)
~~~

Con cuatro sale 24; con cero sale 0.


## Intermedia · Tarjetas para mesas

~~~python
mesas = int(input("Mesas: "))
tarjetas = int(input("Tarjetas por mesa: "))
print("Tarjetas:", mesas * tarjetas)
~~~

Entradas 3/4 y 5/2 producen 12 y 10. Las llamadas anidadas se evalúan de dentro hacia fuera: primero `input`, después `int`.


## Difícil · Informe de bolsas

~~~python
bolsas = int(input("Bolsas: "))
total = bolsas * 3
print("Objetos:", total)
~~~

Respuesta 5: `Objetos: 15`. Respuesta `cinco`: `ValueError` antes de calcular. No confundas convertir con manejar errores.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 6 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Para las tarjetas, introducir 0 mesas conserva la conversión válida y el total es 0 cualquiera que sea la cantidad de tarjetas. Si falla solo al escribir palabras, la multiplicación no es el origen; todavía no se captura ValueError aquí. Repite con 2 mesas y 5 tarjetas.
