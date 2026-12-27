# Rectifica tu solución · Python 04

[← Volver a la práctica](../capitulos/04-toma-decisiones-con-if.md) · [Pistas](./04-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Rifa

~~~python
cantidad = int(input("Cuantas boletas quieres? "))
if cantidad < 1:
    print("Debes pedir al menos una boleta.")
else:
    total = cantidad * 8
    print("Total:", total, "pesos")
~~~

−1 y 0: aviso. 1: 8 pesos. El límite es uno, no cero.


## Intermedia · Sala de actividades

~~~python
capacidad = 6
solicitud = int(input("Asientos: "))
if capacidad < solicitud:
    print("No cabe la solicitud")
else:
    print("Sobran:", capacidad - solicitud)
~~~

Para 4 sobran 2; para 6 sobran 0; para 7 hay aviso. Se supone que la solicitud es positiva, tal como indica el enunciado.


## Difícil · Cobro de taller

~~~python
cantidad = int(input("Reservas: "))
if cantidad < 1:
    print("No disponible")
else:
    print("Total:", cantidad * 9)
~~~

Con −1 y 0 no hay total; con 1 y 3 hay 9 y 27. El código inicial compara con cero, por lo que admite cero; la regla del negocio exige al menos una.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 10 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Para la rifa cobrar con cero revela una comparación mal situada; para la sala rechazar 6 revela un límite exclusivo incorrecto. Prueba un almacén con capacidad 3 y solicitudes 2,3,4 antes de añadir otras reglas.
